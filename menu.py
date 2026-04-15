#menu.py
class Menu:
    def __init__(self, contact_ui, active_account):
        self.contact_ui = contact_ui
        self.active_account = active_account

    def main_menu(self):
        while True:
            print("1. Add Contact.")
            print("2. View Contact.")
            print("3. Delete Contact.")
            print("4. Favorite Menu.")
            print("5. Group Menu.")
            print("E. Exit.")

            choice = input("Enter your choice :")

            if choice == '1':
                self.contact_ui.add_contact()
            elif choice == '2':
                self.contact_ui.view_contacts()
            elif choice == '3':
                self.contact_ui.delete_contact()
            elif choice == '4':
                self.favorite_menu()
            elif choice == '5':
                self.group_menu()
            elif choice.lower() == 'e':
                break
            else:
                print("Invalid choice try again.")

    def favorite_menu(self):
        while True:
            print("1. Add to Favorite.")
            print("2. Remove from Favorite.")
            print("3. View Favorite.")
            print("E. Back.")

            choice = input("Enter your choice :")
            if choice == '1':
                self.contact_ui.add_favorite_contact()
            elif choice == '2':
                self.contact_ui.remove_favorite_contact()
            elif choice == '3':
                self.contact_ui.view_favorite_contacts()
            elif choice.lower() == 'e':
                break
            else:
                print("Invalid choice try again.")        
    
    def group_menu(self):
        while True:
            print("1. Create a group.")
            print("2. Add to Group.")
            print("3. Remove From Group.")
            print("4. Show All Group.")

            choice = input("Enter your choice :")

            if choice == '1':
                self.contact_ui.make_a_group()
            elif choice == '2':
                self.contact_ui.add_to_group()
            elif choice == '3':
                self.contact_ui.remove_from_group()
            elif choice == '4':
                self.contact_ui.show_all_groups()
                