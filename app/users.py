"""Tiny user lookup service backed by SQLite.

Clean baseline. PRs against this file deliberately introduce bugs.
"""

from __future__ import annotations

import sqlite3
from dataclasses import dataclass


@dataclass
class User:
    id: int
    email: str
    name: str


def get_user(conn: sqlite3.Connection, user_id: int) -> User | None:
    cursor = conn.cursor()
    cursor.execute("SELECT id, email, name FROM users WHERE id = ?", (user_id,))
    row = cursor.fetchone()
    if row is None:
        return None
    return User(id=row[0], email=row[1], name=row[2])
