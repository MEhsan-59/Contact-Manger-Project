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

    def add_favorite_contact(self, index):
        return self.repo.update_favorite_contact(index, 'y')

    def remove_favorite_contact(self, index):
        return self.repo.update_favorite_contact(index, 'n')

    def view_favorite_contacts(self):
        return self.repo.view_favorite_contacts()

    def make_a_group(self, index, g_name):
        return self.repo.make_a_group(index, g_name)

    def add_to_group(self, index, g_name):
        return self.repo.add_to_group(index, g_name)

    def check_group(self, g_name):
        return self.repo.check_group(g_name)

    def get_group_contact(self, g_name):
        return self.repo.get_group_contact(g_name)
    
    def remove_from_group(self, g_name, index):
        return self.repo.remove_from_group(g_name, index)

    def check_contact_group(self, index):
        return self.repo.check_contact_group(index)

    def get_all_groups(self):
        return self.repo.get_all_groups()