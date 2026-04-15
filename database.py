#database.py
import sqlite3
from contextlib import contextmanager

class DatabaseConnection:
    @contextmanager
    def get_session(self, db_name):
        conn = None
        try:
            conn = sqlite3.connect(db_name)
            conn.row_factory = sqlite3.Row
            conn.execute("PRAGMA foreign_keys = ON")
            yield conn
            conn.commit()
        except sqlite3.Error as e:
            if conn:
                conn.rollback()
            print(f"DATABASE ERROR {e}")
        finally:
            if conn:
                conn.close()