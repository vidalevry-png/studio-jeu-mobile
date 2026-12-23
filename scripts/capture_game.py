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
SCHEME = "http"
HOST = "127.0.0.1"
BASE_URL = f"{SCHEME}://{HOST}:{PORT}"


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


def start_server():
    handler = partial(QuietHandler, directory=".")
    server = ThreadingHTTPServer((HOST, PORT), handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server


def open_and_enter_game(page, url, wait_sec=1.8):
    page.goto(url, wait_until="domcontentloaded", timeout=20000)
    page.wait_for_selector("canvas", state="visible", timeout=10000)
    time.sleep(wait_sec)
    scene_name = page.evaluate("() => window.__SURGE_SCENE__ || null")
    if scene_name != "GameScene":
        box = page.evaluate(
            """() => {
                const c = document.querySelector('canvas');
                if (!c) return null;
                const r = c.getBoundingClientRect();
                return { x: r.left + r.width / 2, y: r.top + r.height * 0.775 };
            }"""
        )
        if box:
            page.mouse.click(box["x"], box["y"])
        else:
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
    errors = []
    telemetry = {
        "capture_ok": False,
        "fps_estimate": None,
        "canvas": None,
        "short_canvas": None,
        "scene": None,
        "malus_scene": None,
        "has_surge_config": False,
        "surge_config_version": None,
        "render_mode": None,
        "error_count": 0,
    }

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            context = browser.new_context(
                viewport={"width": 390, "height": 844},
                device_scale_factor=2,
                is_mobile=True,
                has_touch=True,
            )
            page = context.new_page()
            page.on("pageerror", lambda err: errors.append(f"PAGEERROR: {err}"))
            page.on(
                "console",
                lambda msg: errors.append(f"CONSOLE {msg.type}: {msg.text}")
                if msg.type == "error"
                else None,
            )

            # 1. Écran titre normal
            page.goto(f"{BASE_URL}/index.html", wait_until="domcontentloaded", timeout=20000)
            page.wait_for_selector("canvas", state="visible", timeout=10000)
            time.sleep(1.8)
            page.screenshot(path=os.path.join(OUT_DIR, "01_title.png"))

            # 2. Grille gameplay showcase (?qa=1)
            telemetry["scene"] = open_and_enter_game(
                page, f"{BASE_URL}/index.html?qa=1", wait_sec=1.8
            )
            cfg_info = page.evaluate(
                """() => {
                    const ok = typeof window.SURGE_CONFIG === 'object' && window.SURGE_CONFIG !== null;
                    return {
                        ok,
                        version: ok ? (window.SURGE_CONFIG.version || null) : null,
                        renderMode: window.__SURGE_RENDER_MODE__ || null
                    };
                }"""
            )
            telemetry["has_surge_config"] = cfg_info["ok"]
            telemetry["surge_config_version"] = cfg_info["version"]
            telemetry["render_mode"] = cfg_info["renderMode"]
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
            page.mouse.move(110, 520)
            page.mouse.down()
            page.mouse.move(175, 520, steps=6)
            page.mouse.move(240, 460, steps=6)
            time.sleep(0.25)
            page.screenshot(path=os.path.join(OUT_DIR, "03_action.png"))
            page.mouse.up()
            time.sleep(0.3)

            # 5. État malus actif (?qa=malus)
            telemetry["malus_scene"] = open_and_enter_game(
                page, f"{BASE_URL}/index.html?qa=malus", wait_sec=1.0
            )
            page.screenshot(path=os.path.join(OUT_DIR, "04_malus.png"))
            context.close()

            # 6. Viewport court (390x700) façon Chrome Android avec barres navigateur
            short_ctx = browser.new_context(
                viewport={"width": 390, "height": 700},
                device_scale_factor=2,
                is_mobile=True,
                has_touch=True,
            )
            short_page = short_ctx.new_page()
            open_and_enter_game(short_page, f"{BASE_URL}/index.html?qa=1", wait_sec=1.5)
            telemetry["short_canvas"] = short_page.evaluate(
                """() => {
                    const c = document.querySelector('canvas');
                    if (!c) return null;
                    const r = c.getBoundingClientRect();
                    return {
                        width: Math.round(r.width),
                        height: Math.round(r.height),
                        bottom: Math.round(r.bottom),
                        viewportH: window.innerHeight
                    };
                }"""
            )
            short_page.screenshot(path=os.path.join(OUT_DIR, "05_short_390x700.png"))
            short_ctx.close()

            browser.close()
            telemetry["capture_ok"] = True
    except Exception as e:
        errors.append(f"CAPTURE_EXCEPTION: {e}")
    finally:
        server.shutdown()

    telemetry["error_count"] = len(errors)
    with open(os.path.join(OUT_DIR, "telemetry.json"), "w", encoding="utf-8") as f:
        json.dump(telemetry, f, indent=2, ensure_ascii=False)

    with open(os.path.join(OUT_DIR, "console_errors.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(errors) if errors else "Aucune erreur console détectée.")

    print(
        f"Captures (ok={telemetry['capture_ok']}, scene={telemetry['scene']}, "
        f"malus={telemetry['malus_scene']}, cfg={telemetry['has_surge_config']}, "
        f"mode={telemetry['render_mode']}, FPS={telemetry['fps_estimate']}, erreurs={len(errors)})."
    )


if __name__ == "__main__":
    main()
