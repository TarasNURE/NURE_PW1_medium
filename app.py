"""Small REST API for personal notes."""
import json
import os
import sqlite3
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

DATABASE_URL = os.getenv("DATABASE_URL")
SQLITE_PATH = os.getenv("SQLITE_PATH", "notes.db")


@contextmanager
def database():
    if DATABASE_URL:
        import psycopg
        conn = psycopg.connect(DATABASE_URL)
    else:
        conn = sqlite3.connect(SQLITE_PATH)
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def initialize():
    with database() as conn:
        id_type = "SERIAL" if DATABASE_URL else "INTEGER"
        conn.execute(
            f"CREATE TABLE IF NOT EXISTS notes "
            f"(id {id_type} PRIMARY KEY, title TEXT NOT NULL)"
        )


class API(BaseHTTPRequestHandler):
    def reply(self, status, data):
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/health":
            self.reply(200, {"status": "ok", "database":
                             "postgresql" if DATABASE_URL else "sqlite"})
        elif self.path == "/notes":
            with database() as conn:
                rows = conn.execute(
                    "SELECT id, title FROM notes ORDER BY id"
                ).fetchall()
            self.reply(200, [{"id": row[0], "title": row[1]} for row in rows])
        else:
            self.reply(404, {"error": "Not found"})

    def do_POST(self):
        if self.path != "/notes":
            self.reply(404, {"error": "Not found"})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if not 0 < length <= 8192:
                raise ValueError
            data = json.loads(self.rfile.read(length))
            title = data["title"]
            if not isinstance(title, str) or not title.strip():
                raise ValueError
            title = title.strip()
        except (ValueError, KeyError, TypeError):
            self.reply(400, {"error": "A non-empty title is required"})
            return
        with database() as conn:
            marker = "%s" if DATABASE_URL else "?"
            row = conn.execute(
                f"INSERT INTO notes (title) VALUES ({marker}) RETURNING id",
                (title,),
            ).fetchone()
        self.reply(201, {"id": row[0], "title": title})


if __name__ == "__main__":
    initialize()
    port = int(os.getenv("PORT", "8000"))
    print(f"Notes API: http://localhost:{port}", flush=True)
    ThreadingHTTPServer(("0.0.0.0", port), API).serve_forever()
