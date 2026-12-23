import json
import os
import shutil
import threading
import time
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.sync_api import sync_playwright

OUT_DIR = "docs/screenshots"
PORT = 8765


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


def start_server():
    handler = partial(QuietHandler, directory=".")
    server = ThreadingHTTPServer(("127.0.0.1", PORT), handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server


def open_and_enter_game(page, url, wait_sec=1.8):
    page.goto(url, wait_until="networkidle", timeout=20000)
    time.sleep(wait_sec)
    scene_name = page.evaluate("() => window.__SURGE_SCENE__ || null")
    if scene_name != "GameScene":
        page.mouse.click(195, 655)
        time.sleep(1.5)
        scene_name = page.evaluate("() => window.__SURGE_SCENE__ || 'unknown'")
    return scene_name


def main():
    os.makedirs(OUT_DIR, exist_ok=True)

    curr_gp = os.path.join(OUT_DIR, "02_gameplay.png")
    prev_gp = os.path.join(OUT_DIR, "02_gameplay_prev.png")
    if os.path.exists(curr_gp):
        shutil.copyfile(curr_gp, prev_gp)

    server = start_server()
    for name in ("01_title", "02_gameplay", "03_action", "04_malus", "05_short_viewport"):
        path = os.path.join(OUT_DIR, name + ".png")
        if os.path.exists(path):
            os.remove(path)
    errors = []
    telemetry = {
        "fps_estimate": None,
        "canvas": None,
        "scene": None,
        "malus_scene": None,
        "has_surge_config": False,
        "error_count": 0,
    }

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True, executable_path=os.getenv("CHROMIUM_PATH"))
            context = browser.new_context(
                viewport={"width": 390, "height": 844},
                device_scale_factor=2,
                is_mobile=True,
                has_touch=True,
            )
            page = context.new_page()
            # Chrome requests this optional icon on every navigation.
            page.route(f"http://127.0.0.1:{PORT}/favicon.ico", lambda route: route.fulfill(status=204))
            if os.getenv("PHASER_JS"):
                page.route("**/phaser.min.js", lambda route: route.fulfill(
                    path=os.environ["PHASER_JS"], content_type="application/javascript"))
            page.on("pageerror", lambda err: errors.append(f"PAGEERROR: {err}"))
            page.on(
                "console",
                lambda msg: errors.append(f"CONSOLE {msg.type} {msg.location.get('url')}: {msg.text}")
                if msg.type == "error"
                else None,
            )

            # 1. Écran titre normal
            page.goto(
                f"http://127.0.0.1:{PORT}/index.html",
                wait_until="networkidle",
                timeout=20000,
            )
            time.sleep(1.8)
            page.screenshot(path=os.path.join(OUT_DIR, "01_title.png"))

            # 2. Grille gameplay showcase (?qa=1)
            telemetry["scene"] = open_and_enter_game(
                page, f"http://127.0.0.1:{PORT}/index.html?qa=1", wait_sec=1.8
            )
            telemetry["has_surge_config"] = page.evaluate(
                "() => typeof window.SURGE_CONFIG === 'object' && window.SURGE_CONFIG !== null"
            )
            check_board(page, 2)
            page.screenshot(path=curr_gp)

            # 3. Télémétrie canvas + FPS estimé
            telemetry["canvas"] = page.evaluate(
                """() => {
                    const c = document.querySelector('canvas');
                    if (!c) return null;
                    const r = c.getBoundingClientRect();
                    return {
                        width: Math.round(r.width),
                        height: Math.round(r.height),
                        internalW: c.width,
                        internalH: c.height
                    };
                }"""
            )
            telemetry["fps_estimate"] = page.evaluate(
                """() => new Promise(resolve => {
                    let frames = 0;
                    const start = performance.now();
                    function step(now) {
                        frames++;
                        if (now - start >= 600) {
                            resolve(Math.round((frames * 1000) / (now - start)));
                        } else {
                            requestAnimationFrame(step);
                        }
                    }
                    requestAnimationFrame(step);
                })"""
            )

            # 4. Glissé de doigt en action
            # Three adjacent cells of the initial board, including a wildcard.
            drag(page, [[2,4],[3,5],[2,6]])
            page.wait_for_function("window.__SURGE_QA__.chain.length === 3", timeout=3500)
            page.screenshot(path=os.path.join(OUT_DIR, "03_action.png"))
            page.mouse.up()
            page.wait_for_function("window.__SURGE_QA__.firstSnapDone && !window.__SURGE_QA__.isAnimating", timeout=6000)

            # 5. État malus actif (?qa=malus)
            telemetry["malus_scene"] = open_and_enter_game(
                page, f"http://127.0.0.1:{PORT}/index.html?qa=malus", wait_sec=1.0
            )
            check_board(page, 4)
            page.screenshot(path=os.path.join(OUT_DIR, "04_malus.png"))
            page.set_viewport_size({"width": 390, "height": 700})
            open_and_enter_game(page, f"http://127.0.0.1:{PORT}/index.html?qa=1")
            check_board(page, 2)
            page.screenshot(path=os.path.join(OUT_DIR, "05_short_viewport.png"))


            browser.close()
    except Exception as e:
        errors.append(f"CAPTURE_EXCEPTION: {e}")
    finally:
        server.shutdown()
        server.server_close()

    telemetry["error_count"] = len(errors)
    with open(os.path.join(OUT_DIR, "telemetry.json"), "w", encoding="utf-8") as f:
        json.dump(telemetry, f, indent=2, ensure_ascii=False)

    with open(os.path.join(OUT_DIR, "console_errors.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(errors) if errors else "Aucune erreur console détectée.")

    print(
        f"Captures terminées (scene={telemetry['scene']}, "
        f"malus={telemetry['malus_scene']}, cfg={telemetry['has_surge_config']}, "
        f"FPS={telemetry['fps_estimate']}, erreurs={len(errors)})."
    )


    if errors:
        raise SystemExit("\n".join(errors))


def check_board(page, sector):
    ok = page.evaluate("""sector => {
        const g = window.__SURGE_QA__, r = document.querySelector('canvas').getBoundingClientRect();
        return window.__SURGE_SCENE__ === 'GameScene' && window.SURGE_CONFIG &&
            g.currentSector.id === sector && Number(g.scoreText.text) === g.score &&
            g.score > 0 && g.rushActive === (sector === 4) &&
            g.grid.length === 8 && g.grid.every(row => row.length === 6) &&
            r.width > 0 && r.height > 0 && r.bottom <= innerHeight+1 && r.top >= -1 &&
            Math.abs(r.left - (innerWidth-r.width)/2) < 2;
    }""", sector)
    if not ok:
        raise RuntimeError(f"Invalid board, score, rush or canvas for sector {sector}")


def drag(page, cells):
    points = page.evaluate("""cells => {
        const g = window.__SURGE_QA__, r = document.querySelector('canvas').getBoundingClientRect();
        return cells.map(([x,y]) => {
            const p = g.cellCenter(x,y);
            return [r.left+p.x*r.width/g.W, r.top+p.y*r.height/g.H];
        });
    }""", cells)
    page.mouse.move(*points[0])
    page.mouse.down()
    for x, y in points[1:]:
        page.mouse.move(x, y, steps=4)


if __name__ == "__main__":
    main()
