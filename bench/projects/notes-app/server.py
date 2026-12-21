"""Serve the notes page and the report: python3 server.py PORT"""
import csv
import html
import io
import json
import os
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import report


def load():
    with open(os.environ.get("NOTES_DATA", "notes.json"), encoding="utf-8") as f:
        return json.load(f)


def page(notes):
    items = "\n".join("<li>%s</li>" % html.escape(n["title"]) for n in notes)
    return "<!doctype html>\n<title>Notes</title>\n<h1>Notes</h1>\n<ul>\n%s\n</ul>\n" % items


def report_csv(notes):
    out = io.StringIO()
    csv.writer(out).writerows(report.rows(notes))
    return out.getvalue()


ROUTES = {"/": (page, "text/html"), "/report.csv": (report_csv, "text/csv")}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path not in ROUTES:
            self.send_error(404)
            return
        render, kind = ROUTES[self.path]
        try:
            body = render(load()).encode()
        except Exception as error:
            self.log_error("%s: %r", self.path, error)
            self.send_error(500)
            return
        self.send_response(200)
        self.send_header("Content-Type", kind + "; charset=utf-8")
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    ThreadingHTTPServer(("127.0.0.1", int(sys.argv[1])), Handler).serve_forever()
