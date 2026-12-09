"""Show how a local HTTP check can pass on the wrong address."""
from http.client import HTTPConnection
from http.server import BaseHTTPRequestHandler, HTTPServer
from threading import Thread


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()

    def log_message(self, *_):
        pass


def probe(address, port):
    connection = HTTPConnection(address, port, timeout=2)
    try:
        connection.request("GET", "/")
        return connection.getresponse().status
    except ConnectionRefusedError:
        return "refused"
    finally:
        connection.close()


def verify(listener, expectations):
    with HTTPServer((listener, 0), Handler) as server:
        worker = Thread(target=server.serve_forever)
        worker.start()
        try:
            for address, expected in expectations:
                result = probe(address, server.server_port)
                print(f"Listener {listener}, request {address}: {result}")
                if result != expected:
                    raise RuntimeError(f"Expected {expected}, got {result}")
        finally:
            server.shutdown()
            worker.join()


if __name__ == "__main__":
    verify("127.0.0.1", [("127.0.0.1", 200), ("127.0.0.2", "refused")])
    verify("127.0.0.2", [("127.0.0.2", 200)])
