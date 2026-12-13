#!/usr/bin/env python3

import sqlite3
import secrets
from app_token import encode_token


def setup_db(filename: str, flag: str) -> sqlite3.Connection:
    conn = sqlite3.connect(filename)

    conn.executescript("""
        CREATE TABLE user
        (
            id      INTEGER PRIMARY KEY,
            name    TEXT UNIQUE NOT NULL,
            passwd  TEXT NOT NULL,
            profile TEXT NOT NULL,
            note    TEXT NOT NULL
        );
    """)
    conn.execute(f"""
        INSERT INTO user (name, passwd, profile, note)
        VALUES (
            'admin',
            '{secrets.token_hex()}',
            'admin account',
            '{flag}'
        )
    """)

    conn.commit()

    return conn


def create_user(conn: sqlite3.Connection, username: str, password: str) -> int:
    c = conn.execute(
        """
        INSERT INTO user (name, passwd, profile, note)
        VALUES (?, ?, '', '')
    """,
        (username, password),
    )

    assert c.lastrowid
    return c.lastrowid


def login_get_id(conn: sqlite3.Connection, username: str, password: str) -> str | None:
    c = conn.execute(
        "SELECT id FROM user WHERE name=? AND passwd=?", (username, password)
    )
    result = c.fetchone()
    if result:
        return result[0]
    return None


def get_profile_by_id(conn: sqlite3.Connection, uid: int) -> tuple[str, str] | None:
    c = conn.execute(f"SELECT name, profile FROM user WHERE id={uid}")
    return c.fetchone()


def get_self_profile_by_id(conn: sqlite3.Connection, uid: int) -> tuple[str, str, str]:
    c = conn.execute(f"SELECT name, profile, note FROM user WHERE id={uid}")
    ret = c.fetchone()
    if not ret:
        raise Exception("profile not found")
    return ret


def get_profiles(conn: sqlite3.Connection, key: bytes) -> list[tuple[str, str]]:
    c = conn.execute("SELECT id, name FROM user")
    return [
        (encode_token(str(uid).encode("utf8"), key), name) for uid, name in c.fetchall()
    ]


def update_profile(conn: sqlite3.Connection, uid: str, profile: str, note: str) -> None:
    conn.execute("UPDATE user SET profile=?, note=? WHERE id=?", (profile, note, uid))
