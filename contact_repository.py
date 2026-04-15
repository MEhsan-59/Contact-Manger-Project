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
            cursor.execute("""CREATE TABLE IF NOT EXISTS Groups(
                Id INTEGER PRIMARY KEY AUTOINCREMENT,
                Contact_id INTEGER NOT NULL,
                Group_name TEXT NOT NULL,
                Created_at TEXT,
                Added_at TEXT NOT NULL,
                UNIQUE(Group_name, Contact_id),
                FOREIGN KEY(Contact_id) REFERENCES Contact(Id) ON DELETE CASCADE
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
        
    def update_favorite_contact(self, index, favorite):
        with sqlite3.connect(f"{self.active_user}.db") as conn:
            cursor = conn.cursor()
            cursor.execute("UPDATE Contact SET Favorite=? WHERE Id=?", (favorite, index))

    def view_favorite_contacts(self):
        with sqlite3.connect(f"{self.active_user}.db") as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM Contact WHERE Favorite=?", ('y', ))
            return cursor.fetchall()
    
    def get_group_contact(self, g_name):
        with sqlite3.connect(f"{self.active_user}.db") as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT C.* FROM Contact C JOIN Groups G ON G.Contact_id=C.Id WHERE G.Group_name=?", (g_name, ))
            row = cursor.fetchall()
            return row
    
    def remove_from_group(self, g_name, index):
        with sqlite3.connect(f"{self.active_user}.db") as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM Groups WHERE Group_name=? AND Contact_id=?", (g_name, index))
    
    def make_a_group(self, index, g_name):
        with sqlite3.connect(f"{self.active_user}.db") as conn:
            current_time = datetime.now().strftime("%d.%m.%Y %H:%M")
            cursor = conn.cursor()
            cursor.execute("INSERT INTO Groups(Contact_id, Group_name,Added_at, Created_at) VALUES (?,?,?,?)", (index, g_name,current_time, current_time))

    def add_to_group(self, index, g_name):
        try:
            with sqlite3.connect(f"{self.active_user}.db") as conn:
                cursor = conn.cursor()
                cursor.execute("INSERT INTO Groups(Contact_id, Group_name, Added_at) VALUES(?,?,?)", (index, g_name, datetime.now().strftime("%d.%m.%Y %H:%M")))
        except sqlite3.IntegrityError:
            print("Contact already in this group.")

    def check_group(self, g_name):
        with sqlite3.connect(f"{self.active_user}.db") as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM Groups Where Group_name=?", (g_name, ))
            return cursor.fetchall()
    
    def check_contact_group(self, index):
        with sqlite3.connect(f"{self.active_user}.db") as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM Groups WHERE Contact_id=?", (index, ))
            return cursor.fetchall()
    
    def get_all_groups(self):
        with sqlite3.connect(f"{self.active_user}.db") as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT Group_name, COUNT(*) FROM Groups GROUP BY Group_name")
            return cursor.fetchall()