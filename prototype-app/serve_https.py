"""Tiny HTTPS static server for the prototype frontend -- phones require a
secure context (https or localhost) to grant camera access, so plain
`python3 -m http.server` won't do for LAN/phone testing.

    python3 serve_https.py
"""

import http.server
import ssl
from pathlib import Path

CERT_DIR = Path(__file__).resolve().parent.parent / "certs"
PORT = 8080

httpd = http.server.HTTPServer(("0.0.0.0", PORT), http.server.SimpleHTTPRequestHandler)
ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
ctx.load_cert_chain(certfile=str(CERT_DIR / "cert.pem"), keyfile=str(CERT_DIR / "key.pem"))
httpd.socket = ctx.wrap_socket(httpd.socket, server_side=True)

print(f"serving https://0.0.0.0:{PORT} (self-signed cert)")
httpd.serve_forever()
