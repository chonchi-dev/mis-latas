# -*- coding: utf-8 -*-
"""Servidor HTTP local para abrir Mis Latas desde el iPhone por Wi-Fi o en este PC."""

from __future__ import annotations

import functools
import http.server
import socket
import socketserver
import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8080


class Handler(http.server.SimpleHTTPRequestHandler):
    extensions_map = {
        **http.server.SimpleHTTPRequestHandler.extensions_map,
        ".webmanifest": "application/manifest+json",
        ".js": "application/javascript",
        ".json": "application/json",
    }

    def end_headers(self) -> None:
        self.send_header("Cache-Control", "no-cache")
        super().end_headers()


def get_lan_ip() -> str:
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"


def main() -> None:
    ip = get_lan_ip()
    handler = functools.partial(Handler, directory=str(PROJECT_DIR))
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("0.0.0.0", PORT), handler) as httpd:
        print("=" * 56)
        print("  MIS LATAS — Servidor local listo")
        print(f"  En este PC:    http://127.0.0.1:{PORT}")
        print(f"  En tu iPhone:  http://{ip}:{PORT}")
        print("  (Misma red Wi-Fi. Pulsa Ctrl+C para cerrar.)")
        print("=" * 56)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServidor cerrado.")


if __name__ == "__main__":
    main()
