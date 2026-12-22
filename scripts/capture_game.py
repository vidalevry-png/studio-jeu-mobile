import os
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


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    server = start_server()
    errors = []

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

            page.goto(f"http://127.0.0.1:{PORT}/index.html", wait_until="networkidle", timeout=20000)
            time.sleep(2.5)
            page.screenshot(path=os.path.join(OUT_DIR, "01_title.png"))

            # Tente de lancer une partie (tap centre + bas-centre)
            page.mouse.click(195, 520)
            time.sleep(0.8)
            page.mouse.click(195, 422)
            time.sleep(2.0)
            page.screenshot(path=os.path.join(OUT_DIR, "02_gameplay.png"))

            browser.close()
    except Exception as e:
        errors.append(f"CAPTURE_EXCEPTION: {e}")
    finally:
        server.shutdown()

    with open(os.path.join(OUT_DIR, "console_errors.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(errors) if errors else "Aucune erreur console détectée.")

    print(f"Captures terminées dans {OUT_DIR} ({len(errors)} erreur(s) console).")


if __name__ == "__main__":
    main()
