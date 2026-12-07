import sqlite3
from database.scheme import create_db

def init_db():
    conn = get_conn()
    create_db(conn)

def get_conn():
    conn = sqlite3.connect("memory.db")
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn