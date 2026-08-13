from http.server import BaseHTTPRequestHandler,HTTPServer
import json

profile = {
    "name":"lyy",
    "age":"23",
    "degree":"graduator",
    "job":"student"
}
a = {
    "111":"222"
}
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/api/test":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            body = json.dumps(profile)
            self.wfile.write(bytes(body.encode("utf-8")))
        elif self.path == "/api/lyy":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            body = json.dumps(a)
            self.wfile.write(bytes(body.encode("utf-8")))
        else:
            self.send_response(404)
            self.end_headers()

print("后端已启动:http://localhost:8000/api/profile")
HTTPServer(("localhost", 8000), Handler).serve_forever()