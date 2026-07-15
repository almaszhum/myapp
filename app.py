from http.server import HTTPServer, BaseHTTPRequestHandler

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"self.wfile.write(b"Hello from CI/CD - version 2!")

HTTPServer(("", 8080), Handler).serve_forever()
