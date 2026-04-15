#contact_ui.py
from Model import Model

class ContactUI:
    def __init__(self, manager):
        self.manager = manager

    def add_contact(self):
        while True:
            name = input("Enter Contact name :").title()
            if not name.strip():
                print("Empty input is not allowed.")
                continue
            no = input("Enter contact no :")
            if not no.strip():
                print("Empty input is not allowed.")
                continue
            category = input("Enter Category (Friend, Family, Other) ")
            if not category.strip():
                category = 'Other'
            favorite = input("Are it favorite Y/N :").lower()
            if not favorite.strip():
                favorite= 'n'
            self.manager.add_contact(name, no, category, favorite)
            break
