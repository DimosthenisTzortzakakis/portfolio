#!/usr/bin/env python3
"""Local preview with caching OFF, so a refresh always shows the latest build.
    python3 serve.py   ->  http://localhost:8780/
"""
import http.server, functools, pathlib
class H(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store, must-revalidate")
        super().end_headers()
    def log_message(self, *a): pass
http.server.ThreadingHTTPServer(("", 8780), functools.partial(H, directory=str(pathlib.Path(__file__).parent))).serve_forever()
