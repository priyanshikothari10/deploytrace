import json
from http.server import BaseHTTPRequestHandler, HTTPServer

VERSION = "0.1.0"

from prometheus_client import CONTENT_TYPE_LATEST, Counter, generate_latest

HTTP_REQUESTS = Counter(
    "deploytrace_http_requests",
    "HTTP requests served by DeployTrace",
    ["status"],
)

class DevBoardHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = self.path.split("?", 1)[0]

        if path == "/metrics":
            body = generate_latest()
            self.send_response(200)
            self.send_header("Content-Type", CONTENT_TYPE_LATEST)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        if path == "/health":
            HTTP_REQUESTS.labels(status="200").inc()
            self.send_json(200, {"status": "ok", "version": VERSION})
            return

        HTTP_REQUESTS.labels(status="404").inc()
        self.send_json(404, {"error": "Not found"})

    def send_json(self, status_code, data):
        body = json.dumps(data).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)



if __name__ == "__main__":
    with HTTPServer(("0.0.0.0", 8000), DevBoardHandler) as server:
        print("DevBoard is listening on port 8000")
        server.serve_forever()
        