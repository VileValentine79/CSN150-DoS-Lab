
from http.server import HTTPServer, BaseHTTPRequestHandler
import time

requests = {}

LIMIT = 5
WINDOW = 10

class LabServer(BaseHTTPRequestHandler):

    def do_GET(self):
        ip = self.client_address[0]
        now = time.monotonic()

        history = requests.get(ip, [])

        history = [
            t for t in history
            if now - t < WINDOW
        ]

        requests[ip] = history

        if len(history) >= LIMIT:
            self.send_response(429)
            self.end_headers()
            self.wfile.write(b"Too many requests!")
            return

        history.append(now)

        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Lab server is working!")

server = HTTPServer(("127.0.0.1", 8080), LabServer)

print("Protected lab server running!")
print("Rate limiting enabled.")

server.serve_forever()
w
