#contact_repository.py
import sqlite3
from datetime import datetime

class ContactRepository:
    def __init__(self, active_user):
        self.active_user = active_user
        self.create_table()

    def create_table(self):
        with sqlite3.connect(f"{self.active_user}.db") as conn:
            cursor = conn.cursor()
            cursor.execute("PRAGMA FOREIGN_KEYS = ON")
            cursor.execute("""CREATE TABLE IF NOT EXISTS Contact(
                Id INTEGER PRIMARY KEY AUTOINCREMENT,
                Contact_name TEXT NOT NULL,
                Contact_no TEXT NOT NULL,
                Category TEXT NOT NULL,                
                Favorite INTEGER DEFAULT 0,
                DateTime TEXT NOT NULL            
            )""")

    def save_contact(self, contact_name, contact_no, category, favorite):
        with sqlite3.connect(f"{self.active_user}.db") as conn:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO Contact(Contact_name, Contact_no, Category, Favorite, DateTime) VALUES (?,?,?,?,?)", (contact_name, contact_no, category, favorite, datetime.now().strftime("%d.%m.%Y %H:%M")))


    def get_all_contacts(self):
        with sqlite3.connect(f"{self.active_user}.db") as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM Contact")
            row = cursor.fetchall()
            if row:
                return row
    
    def get_contacts_by_name(self, key):
        with sqlite3.connect(f"{self.active_user}.db") as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM Contact WHERE Contact_name LIKE ?", ('%'+key+'%', ))
            row = cursor.fetchall()
            return row
            
    def delete_contact(self, index):
        with sqlite3.connect(f"{self.active_user}.db") as conn:
            cursor = conn.cursor()
            cursor.execute("PRAGMA FOREIGN_KEYS = ON")
            cursor.execute("DELETE FROM Contact WHERE Id=?", (index, ))
       