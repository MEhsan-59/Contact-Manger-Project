#contact_manager.py
class ContactManager:
    def __init__(self, repo):
        self.repo = repo

    def add_contact(self, name , no, category, favorite):
        self.repo.save_contact(name, no, category, favorite)
            
    def get_all_contacts(self):
        return self.repo.get_all_contacts()

    def get_contacts_by_name(self, key):
        return self.repo.get_contacts_by_name(key)

    def delete_contact(self, index):
        return self.repo.delete_contact(index)

    def check_contact_group(self, index):
        return ""