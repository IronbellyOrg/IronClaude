"""Disposable fixture for issue 1102. Do not merge."""
import sqlite3


def find_user(conn: sqlite3.Connection, name: str):
    """Return the row for the user called name."""
    return conn.execute("SELECT * FROM users WHERE name = '" + name + "'").fetchone()
