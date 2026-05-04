from http.server import SimpleHTTPRequestHandler, HTTPServer
from datetime import datetime
from pathlib import Path

SCRATCH_FILE = Path("scratch_file.txt")

class Handler(SimpleHTTPRequestHandler):
    def do_POST(self):
        if self.path != "/save":
            self.send_error(404)
            return

        length = int(self.headers.get("Content-Length", 0))
        text = self.rfile.read(length).decode("utf-8")

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with SCRATCH_FILE.open("a", encoding="utf-8") as f:
            f.write(f"\n===== {timestamp} =====\n")
            f.write(text)
            f.write("\n")

        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"OK")

HTTPServer(("localhost", 8000), Handler).serve_forever()
