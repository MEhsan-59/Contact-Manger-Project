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


        
    def show_contact(self, items):
        if not items:
            print("No Contact available")
            return False
        for item in items:
            item = Model(*item)
            print(f"{item.Id}. {item.Contact_name} | {item.Contact_no} | {item.Category} | {'⭐' if item.Favorite == 'y' else ''} | {item.DateTime}")
        return True
    
    def view_contacts(self):
        items = self.manager.get_all_contacts()
        status = self.show_contact(items)
        if not status:
            return
        key = input("Enter Contact name to search :")
        item = self.manager.get_contacts_by_name(key)
        status = self.show_contact(item)
        if not status:
            return
        return True
    
    def delete_contact(self):
        status = self.view_contacts()
        if not status:
            return
        index = input("Enter index to delete contact :")
        data = self.manager.check_contact_group(index) or None
        print(data)
        if data:
            print(f"If you delete this contact it also deleted from {data[0][2]} Group")
            confirm = input("Are you Confirm (y/n):").lower()
            if confirm != 'y':
                return
            self.manager.delete_contact(int(index))
        self.manager.delete_contact(int(index))
