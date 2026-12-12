"""Reproduce an HTTP health-check path mismatch on loopback."""
import argparse
from http.client import HTTPConnection
from http.server import BaseHTTPRequestHandler, HTTPServer
from threading import Thread


class Target(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200 if self.path == "/health" else 404)
        self.end_headers()

    def log_message(self, *_):
        pass


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--path", choices=["/", "/health"], required=True)
    args = parser.parse_args()
    with HTTPServer(("127.0.0.1", 0), Target) as server:
        server.timeout = 3
        worker = Thread(target=server.handle_request)
        worker.start()
        connection = HTTPConnection("127.0.0.1", server.server_port, timeout=2)
        try:
            connection.request("GET", args.path)
            status = connection.getresponse().status
        finally:
            connection.close()
            worker.join(timeout=3)
    print(f"GET {args.path} -> HTTP {status} (expected 200)")
    return 0 if status == 200 else 1


if __name__ == "__main__":
    raise SystemExit(main())
