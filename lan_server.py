#!/usr/bin/env python3
"""Offline two-phone chess helper. No internet is used.

Put this file in the same folder as chess-phone.html.
Run it on ONE phone:      python3 lan_server.py
Then open the address it prints on BOTH phones.

The friend who runs this file hosts the board. The other phone joins from the
menu: Play on Wi-Fi -> Join, no internet.
"""

import json
import queue
import socket
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
ROOT = Path(__file__).resolve().parent
PAGE = ROOT / "chess-phone.html"

clients = {}
lock = threading.Lock()
last_start = None


def broadcast(text, skip=None):
    with lock:
        for sid, q in list(clients.items()):
            if sid != skip:
                q.put(text)


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    server_version = "GojoChessLocal"

    def log_message(self, fmt, *args):
        pass

    def reply(self, code, body, ctype="text/plain; charset=utf-8"):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        url = urlparse(self.path)
        if url.path == "/lan/events":
            self.events(parse_qs(url.query))
        elif url.path in ("/", "/index.html", "/chess-phone"):
            if not PAGE.exists():
                self.reply(500, b"chess-phone.html is missing next to this file")
                return
            self.reply(200, PAGE.read_bytes(), "text/html; charset=utf-8")
        elif url.path == "/lan/ping":
            self.reply(200, b"ok")
        else:
            self.reply(404, b"not found")

    def events(self, query):
        sid = (query.get("sid") or ["anon"])[0]
        q = queue.Queue()
        with lock:
            clients[sid] = q
            stored = last_start
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Connection", "keep-alive")
        self.end_headers()
        try:
            self.wfile.write(b": connected\n\n")
            self.wfile.flush()
            if stored:
                self.wfile.write(("data: %s\n\n" % stored).encode("utf-8"))
                self.wfile.flush()
            while True:
                try:
                    item = q.get(timeout=15)
                except queue.Empty:
                    self.wfile.write(b": ping\n\n")
                else:
                    self.wfile.write(("data: %s\n\n" % item).encode("utf-8"))
                self.wfile.flush()
        except (BrokenPipeError, ConnectionResetError, OSError):
            pass
        finally:
            with lock:
                clients.pop(sid, None)
            broadcast(json.dumps({"t": "bye"}), skip=sid)

    def do_POST(self):
        global last_start
        if urlparse(self.path).path != "/lan/send":
            self.reply(404, b"not found")
            return
        try:
            length = int(self.headers.get("Content-Length") or 0)
            data = json.loads(self.rfile.read(length) or b"{}")
            sid = str(data.get("sid") or "")
            msg = data.get("msg") or {}
            text = json.dumps(msg)
        except (ValueError, OSError):
            self.reply(400, b"bad request")
            return
        if isinstance(msg, dict) and msg.get("t") == "start":
            last_start = text
        broadcast(text, skip=sid)
        self.reply(204, b"")


def lan_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        return s.getsockname()[0]
    except OSError:
        try:
            for addr in socket.gethostbyname_ex(socket.gethostname())[2]:
                if not addr.startswith("127."):
                    return addr
        except OSError:
            pass
        return "127.0.0.1"
    finally:
        s.close()


def main():
    if not PAGE.exists():
        print("chess-phone.html is not in this folder. Put both files together.")
    ip = lan_ip()
    print("")
    print("  Offline chess room is on. No internet is used.")
    print("  Open this on both phones:  http://%s:%d/" % (ip, PORT))
    print("  Keep this window open while you play. Press Ctrl+C to stop.")
    print("")
    server = ThreadingHTTPServer(("0.0.0.0", PORT), Handler)
    server.daemon_threads = True
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("Stopped.")


if __name__ == "__main__":
    main()
