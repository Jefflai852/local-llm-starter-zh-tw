"""私人知識庫網頁，只接受本機同源請求。"""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import json
import webbrowser
import kb

PAGE = Path(__file__).with_name("library.html")


class Library(BaseHTTPRequestHandler):
    def send_data(self, body, mime="application/json", status=200):
        data = body.encode()
        self.send_response(status)
        self.send_header("Content-Type", mime + "; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Security-Policy", "default-src 'self'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; frame-ancestors 'none'; base-uri 'none'")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def allowed(self):
        return self.headers.get("Host") == self.server.host

    def do_GET(self):
        if not self.allowed() or self.path != "/":
            return self.send_error(404)
        self.send_data(PAGE.read_text(encoding="utf8"), "text/html")

    def do_POST(self):
        if (not self.allowed() or self.headers.get("Origin") != "http://" + self.server.host
                or self.headers.get("Content-Type") != "application/json"):
            return self.send_error(403)
        root = self.server.root
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= 2000000:
                raise ValueError
            data = json.loads(self.rfile.read(size))
            if self.path == "/add":
                name, content = data["name"].strip(), data["content"]
                if (not name or name.startswith('.') or any(c in name for c in '/\\:')
                        or Path(name).suffix.lower() not in {".txt", ".md"}
                        or not content.strip() or '\x00' in content):
                    raise ValueError
                with (root / name).open("x", encoding="utf8") as file:
                    file.write(content)
                result = {"saved": True}
            elif self.path == "/list":
                result = {"folder": str(root), "files": sorted(
                    str(p.relative_to(root)) for p in root.rglob("*")
                    if p.suffix.lower() in {".txt", ".md"} and p.is_file()
                    and not p.is_symlink() and not any(
                        part.startswith('.') for part in p.relative_to(root).parts))}
            elif self.path == "/search":
                question = data["question"].strip()
                if not 0 < len(question) <= 300:
                    raise ValueError
                result = {"answer": kb.answer(root, question, data.get("ai") is True)}
            else:
                return self.send_error(404)
            self.send_data(json.dumps(result))
        except FileExistsError:
            self.send_data('{"error":"已有同名文件，請改名。"}', status=409)
        except (ValueError, TypeError, KeyError, AttributeError, OSError):
            self.send_data('{"error":"請檢查檔名、內容、大小及資料夾權限。"}', status=400)


def create_server(root):
    if root.is_symlink():
        raise ValueError("請使用實體資料夾")
    root.mkdir(mode=0o700, exist_ok=True)
    server = ThreadingHTTPServer(("127.0.0.1", 0), Library)
    server.host = "127.0.0.1:" + str(server.server_port)
    server.root = root
    return server


if __name__ == "__main__":
    with create_server(kb.ROOT) as server:
        url = "http://" + server.host
        print("在瀏覽器開啟", url, "按 Ctrl+C 關閉服務")
        webbrowser.open(url)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
