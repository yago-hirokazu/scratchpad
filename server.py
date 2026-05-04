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

        new_entry = f"\n===== {timestamp} =====\n{text}\n\n"

        if not SCRATCH_FILE.exists():
            SCRATCH_FILE.touch()
            old_content = ""
        else:
            # 既存内容を読む（ファイルがあれば）
            old_content = SCRATCH_FILE.read_text(encoding="utf-8")

        # 先頭に新しい内容を追加して上書き
        SCRATCH_FILE.write_text(new_entry + old_content, encoding="utf-8")

        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"OK")

HTTPServer(("localhost", 8000), Handler).serve_forever()
