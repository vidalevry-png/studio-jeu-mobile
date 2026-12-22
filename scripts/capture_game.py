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


def main():
    os.makedirs(OUT_DIR, exist_ok=True)

    # Conserve le gameplay du cycle précédent pour le comparatif Avant / Après
    curr_gp = os.path.join(OUT_DIR, "02_gameplay.png")
    prev_gp = os.path.join(OUT_DIR, "02_gameplay_prev.png")
    if os.path.exists(curr_gp):
        shutil.copyfile(curr_gp, prev_gp)

    server = start_server()
    errors = []
    telemetry = {"fps_estimate": None, "canvas": None, "error_count": 0}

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

            # ?qa=1 est ignoré si non géré, et
