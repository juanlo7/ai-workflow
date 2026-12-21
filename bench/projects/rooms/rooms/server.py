"""The HTTP API: GET and POST /bookings, DELETE /bookings/<id>."""

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

from rooms.store import Conflict, Store


def make_handler(store):
    class Handler(BaseHTTPRequestHandler):
        def reply(self, status, body):
            data = json.dumps(body).encode()
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def do_GET(self):
            url = urlparse(self.path)
            if url.path != "/bookings":
                return self.reply(404, {"error": "not found"})
            room = parse_qs(url.query).get("room", [None])[0]
            self.reply(200, store.list(room))

        def do_POST(self):
            if self.path != "/bookings":
                return self.reply(404, {"error": "not found"})
            length = int(self.headers.get("Content-Length", 0))
            try:
                b = json.loads(self.rfile.read(length))
                new_id = store.book(b["room"], b["start"], b["end"], b["who"])
            except Conflict:
                return self.reply(409, {"error": "room already booked"})
            except (KeyError, ValueError) as e:
                return self.reply(400, {"error": str(e)})
            self.reply(201, {"id": new_id})

        def do_DELETE(self):
            parts = self.path.strip("/").split("/")
            if len(parts) != 2 or parts[0] != "bookings" or not parts[1].isdigit():
                return self.reply(404, {"error": "not found"})
            store.cancel(int(parts[1]))
            self.reply(204, {})

        def log_message(self, *args):
            pass

    return Handler


def serve(port, db_path):
    server = ThreadingHTTPServer(("127.0.0.1", port), make_handler(Store(db_path)))
    server.serve_forever()
