#Initialiser un mot de passe et demander à un nouvel utilisatateur de se connecter

class User: 
	def __init__(self, name, role="user", passkey="", status=""):
		self.name = name
		self.role = role
		self.passkey = passkey
		self.status = status

	def get_status(self):
		return self.status
	def get_passkey(self):
			return self.passkey
	def get_role(self):
				return self.role
	def get_data(self):
		return self.name, self.role, self.passkey, self.status


class Admin(User):
	def __init__(self, name, passkey="", status=""): 
		super().__init__(name, "admin", passkey, status)



personne = User("Thierry", "user", "gocode", "Active")

p2 = Admin("Thierry", "gocode", "Active")

print(personne.get_data())
print(p2.get_data())