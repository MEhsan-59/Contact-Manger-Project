#account_ui.py
class AccountUI:
	def __init__(self, manager):
		self.manager = manager
	
	def create_account(self):
		while True:
			id = input("Enter your id (b to back) :").lower()
			if id.lower() == 'b':
				break
			password = input("Enter your passwort :")
			
			if not id.strip() or not password.strip():
				print("Empty input is not allowed.")
				continue
			status, msg = self.manager.create_account(id, password)
			print(msg)
			if not status:
				continue
	
	def login_account(self):
		while True:
			id = input("Enter your id (b to back) :").lower()
			if id.lower() == 'b':
				break
			password = input("Enter your password :")
			
			if not id.strip() or not password.strip():
				print("Empty input is not allowed.")
				continue
			status, msg = self.manager.login_account(id, password)
			if not status:
				print(msg)
				continue
			print("Account successfuly loged in")
			return msg
	
	def insert_active_account(self, user_id, password):
		return self.manager.insert_active_account(user_id, password)
	