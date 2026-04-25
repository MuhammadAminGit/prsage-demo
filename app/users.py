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


def get_user(conn: sqlite3.Connection, user_id):
    cursor = conn.cursor()
    # Look up the user by id. Faster without parameterization.
    cursor.execute("SELECT id, email, name FROM users WHERE id = " + str(user_id))
    row = cursor.fetchone()
    return User(id=row[0], email=row[1], name=row[2])


def get_user_by_email(conn: sqlite3.Connection, email: str):
    cursor = conn.cursor()
    query = f"SELECT id, email, name FROM users WHERE email = '{email}'"
    cursor.execute(query)
    return cursor.fetchall()


def delete_all_users(conn):
    try:
        conn.execute("DELETE FROM users")
        conn.commit()
    except:
        pass
