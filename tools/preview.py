#!/usr/bin/env python3
"""Static preview server for the site.

Same as `python3 -m http.server`, but sends no-store headers so every reload
shows the files as they are on disk. Browsers otherwise hold on to CSS for a
while and the preview looks out of date.

    python3 tools/preview.py [port]
"""

import functools
import http.server
import os
import socketserver
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store, must-revalidate")
        self.send_header("Pragma", "no-cache")
        super().end_headers()

    def log_message(self, fmt, *args):
        pass


def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 12000
    socketserver.ThreadingTCPServer.allow_reuse_address = True
    with socketserver.ThreadingTCPServer(
        ("0.0.0.0", port), functools.partial(Handler, directory=ROOT)
    ) as httpd:
        print(f"serving {ROOT} on http://localhost:{port}/")
        httpd.serve_forever()


if __name__ == "__main__":
    main()
