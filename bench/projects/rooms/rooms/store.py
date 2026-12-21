"""Bookings, kept in a SQLite file."""

import sqlite3


class Conflict(Exception):
    """The room is already booked at that time."""


class Store:
    def __init__(self, path):
        self.db = sqlite3.connect(path, check_same_thread=False)
        self.db.execute(
            "CREATE TABLE IF NOT EXISTS bookings ("
            "id INTEGER PRIMARY KEY, room TEXT, start TEXT, end TEXT, who TEXT)"
        )

    def book(self, room, start, end, who):
        if start >= end:
            raise ValueError("start must be before end")
        clash = self.db.execute(
            "SELECT 1 FROM bookings WHERE room = ? AND start < ? AND end > ?",
            (room, end, start),
        ).fetchone()
        if clash:
            raise Conflict(room)
        cur = self.db.execute(
            "INSERT INTO bookings (room, start, end, who) VALUES (?, ?, ?, ?)",
            (room, start, end, who),
        )
        self.db.commit()
        return cur.lastrowid

    def list(self, room=None):
        query = "SELECT id, room, start, end, who FROM bookings"
        args = ()
        if room:
            query += " WHERE room = ?"
            args = (room,)
        rows = self.db.execute(query + " ORDER BY start", args).fetchall()
        keys = ("id", "room", "start", "end", "who")
        return [dict(zip(keys, r, strict=True)) for r in rows]

    def cancel(self, booking_id):
        self.db.execute("DELETE FROM bookings WHERE id = ?", (booking_id,))
        self.db.commit()
