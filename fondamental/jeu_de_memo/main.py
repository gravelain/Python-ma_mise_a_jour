import random
import time
import os


def clear_screen():
    if os.name == "posix":
        os.system("clear")
    else:
        os.system("cls")


score = 0
continuer = 1
sequence = ""

# Génération de la séquence initiale (4 chiffres)

while len(sequence) < 4:
    sequence += str(random.randint(0, 9))


while continuer == 1:

    # 1 - Ajouter un nouveau chiffre
    sequence += str(random.randint(0, 9))

    # 2 - Nettoyer l'écran
    clear_screen()
    print("Retenez la séquence...")
    time.sleep(1)

    # 3 - Afficher la séquence
    clear_screen()
    print(sequence)
    time.sleep(3)

    # 4 - Effacer l'écran
    clear_screen()

    reponse = input("Entrez la séquence : ")

    # 5 - Vérification
    if reponse == sequence:

        score += 1

        print(f"\nBonne réponse ! Votre score est : {score}")
        time.sleep(1)

    else:

        print("\nMauvaise réponse !")
        print(f"La séquence était : {sequence}")
        print(f"Votre score final est : {score}")

        continuer = 0