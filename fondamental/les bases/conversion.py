print("Mes conversions de variables")

prenom = input("Quel est votre prénom ? ")
age = input("Quel est votre age ? ")

i = 1

while(i==1):
    try:
        age = int(age)
        i=0
    except ValueError:
        print("Vous devez entrer un nombre entier pour l'âge.")
        age = input("Quel est votre age ? ")
    else:
        print(f"Vous avez {age} ans")

