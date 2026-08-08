#Programme qui va faire déviner à l'utilisateur un nombre magique entre 1 et 100
import random

def main():
    recommencer = "o"
    while recommencer == "o":
        nombre_de_vie = 5

        nb_minimal = 1
        nb_maximal = 100

        nombre_magique = random.randint(nb_minimal, nb_maximal)

        while nombre_de_vie > 0:
            print("Vous avez " + str(nombre_de_vie) + " vies")
            try:
                nombre_utilisateur = int(input("Devinez le nombre magique entre " + str(nb_minimal) + " et " + str(nb_maximal) + " : "))
            except ValueError:
                print("Veuillez entrer un nombre valide.")
                continue    
            if nombre_utilisateur == nombre_magique:
                print("Bravo ! Vous avez trouvé le nombre magique qui était : " + str(nombre_magique))
                break
            elif nombre_utilisateur < nombre_magique:
                print("Le nombre magique est plus grand que " + str(nombre_utilisateur))
            else:
                print("Le nombre magique est plus petit que " + str(nombre_utilisateur))
            nombre_de_vie -= 1

        if nombre_de_vie == 0:
            print("Dommage ! Vous avez perdu. Le nombre magique était : " + str(nombre_magique))

        recommencer = input("Voulez-vous recommencer ? (o/n) : ")

main()