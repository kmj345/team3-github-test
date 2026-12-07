from http.server import BaseHTTPRequestHandler, HTTPServer

VERSION = "v1"


def get_message():
    return f"Hello {VERSION}"


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = get_message().encode("utf-8")

        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()