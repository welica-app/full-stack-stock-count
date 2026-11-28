import argparse
import json
from contextlib import closing
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlsplit

from stock_counts import find_stock, open_database


HOST = "127.0.0.1"
DEFAULT_PORT = 8768


def stock_reply(request_target, database):
    path = urlsplit(request_target)
    if path.path == "/health":
        return 200, {"status": "ok"}
    if path.path != "/stock":
        return 404, {"error": "route_not_found"}

    parameters = parse_qs(path.query, keep_blank_values=True)
    item_codes = parameters.get("item", [])
    if len(item_codes) != 1 or not item_codes[0].strip():
        return 400, {"error": "one_item_code_required"}

    stock = find_stock(database, item_codes[0])
    if stock is None:
        return 404, {"error": "item_not_found"}
    return 200, stock


def run_service(database, port):
    class StockHandler(BaseHTTPRequestHandler):
        def do_GET(self):
            status, reply = stock_reply(self.path, database)
            body = json.dumps(reply).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

    with HTTPServer((HOST, port), StockHandler) as server:
        print(f"Stock service: http://{HOST}:{server.server_port}", flush=True)
        server.serve_forever()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=DEFAULT_PORT)
    arguments = parser.parse_args()

    with closing(open_database()) as database:
        try:
            run_service(database, arguments.port)
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
