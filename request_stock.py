import argparse
from contextlib import closing
from http.client import HTTPConnection

from stock_service import DEFAULT_PORT, HOST


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("path")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT)
    arguments = parser.parse_args()
    if not arguments.path.startswith("/"):
        parser.error("The path must begin with /.")

    with closing(HTTPConnection(HOST, arguments.port, timeout=5)) as connection:
        connection.request("GET", arguments.path)
        reply = connection.getresponse()
        print(f"HTTP {reply.status}")
        print(reply.read().decode("utf-8"))


if __name__ == "__main__":
    main()
