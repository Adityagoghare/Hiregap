import sqlite3, pathlib
PATH = pathlib.Path(__file__).resolve().parent.parent / "hiregap.db"

def conn():
    c = sqlite3.connect(PATH)
    c.row_factory = sqlite3.Row
    c.executescript("""
    CREATE TABLE IF NOT EXISTS analyses(id INTEGER PRIMARY KEY, created TEXT DEFAULT CURRENT_TIMESTAMP,
        title TEXT, score INT, projected INT, data TEXT);
    CREATE TABLE IF NOT EXISTS done(skill TEXT PRIMARY KEY);
    CREATE TABLE IF NOT EXISTS applications(id INTEGER PRIMARY KEY, created TEXT DEFAULT CURRENT_TIMESTAMP,
        company TEXT, role TEXT, applied_on TEXT, callback INT DEFAULT 0, analysis_id INT);
    """)
    return c

def run(sql, args=(), one=False):
    c = conn()
    try:
        cur = c.execute(sql, args)
        rows = [dict(r) for r in cur.fetchall()] if cur.description else []
        c.commit()
        return (rows[0] if rows else None) if one else rows
    finally:
        c.close()

def last_id(sql, args=()):
    c = conn()
    try:
        i = c.execute(sql, args).lastrowid
        c.commit()
        return i
    finally:
        c.close()
