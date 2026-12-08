import json
from http.server import BaseHTTPRequestHandler, HTTPServer

VERSION = "0.1.0"


class DevBoardHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            self.send_json(200, {"status": "ok", "version": VERSION})
        else:
            self.send_json(404, {"error": "Not found"})

    def send_json(self, status_code, data):
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode("utf-8"))


if __name__ == "__main__":
    with HTTPServer(("0.0.0.0", 8000), DevBoardHandler) as server:
        print("DevBoard is running on http://0.0.0.0:8000")
        server.serve_forever()
