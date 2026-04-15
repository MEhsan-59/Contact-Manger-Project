#main.py
from menu import Menu
from contact_ui import ContactUI
from contact_manager import ContactManager
from contact_repository import ContactRepository
import account_system

def main():
    active_account = account_system.main()
    contact_repository = ContactRepository(active_account.user_id)
    contact_manager = ContactManager(contact_repository)
    contact_ui = ContactUI(contact_manager)
    
    if active_account:
        menu = Menu(contact_ui, active_account)
        menu.main_menu()

if __name__ == '__main__':
    main()