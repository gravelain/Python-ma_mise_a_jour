#table de multiplication

def ma_table(min=0, max=0, n=0): 
	test = 0
	while test == 0:
		try:
			n = int(input("Table de multiplication de quel nombre : "))
			test = 1
		except ValueError:
			test = 0
			print("Entrez un nombre entier ! ")
	while test == 1: 
		
		choix = input("Voulez vous entrer le min et le max ? (o / n) : ")
		if choix == "n":
			print("Eh bien, nous allons vous afficher la table de multiplication allant de 1 à 10 par défaut !!! ")
			for i in range(1, 11):
				print(i, "x", n, " = ", str(i*n)) 
				i = i + 1
			fin = input("Voulez vous recommencer ? (o / n) : ")
			if fin == "o":
				test = 1
			elif fin == "n":
				test = 0
		elif choix == "o": 
			try:
				min = int(input("Entrez le min : "))
				max = int(input("Entrez le max : "))

				if min > max :
					print("Le minimum ne doit pas etre plus grand que le maximum")
					test = 0
				else: 
					for i in range(min, max+1):
						print(i, "x", n, " = ", str(i*n)) 
						i = i + 1
					fin = input("Voulez vous recommencer ? (o / n) : ")
					if fin == "o":
						test = 1
					elif fin == "n":
						test = 0
			except ValueError:
				test = 0
				print("Veuillez entrer des nombres entiers ! ")
		else :
			test = 0
			print(" Entrez un choix valide ( o => Oui, n => Non)")


ma_table(1,10,4)
