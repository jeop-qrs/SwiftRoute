"""
SwiftRoute — Database connection helpers.
"""

import sqlite3
from swiftroute.config.theme import DB_NAME


def db():
    """Open and return an SQLite connection with WAL mode and FK support."""
    conn = sqlite3.connect(DB_NAME, timeout=10)
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def _db_exec(sql, params=(), fetchone=False, fetchall=False, commit=False):
    """Execute a single SQL statement, auto-closing the connection."""
    conn = db()
    try:
        c = conn.cursor()
        c.execute(sql, params)
        if commit:
            conn.commit()
            return c.lastrowid
        if fetchone:
            return c.fetchone()
        if fetchall:
            return c.fetchall()
    finally:
        conn.close()
