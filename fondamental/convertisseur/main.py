POUCE_EN_CM = 2.54
CM_EN_POUCE = 0.394

RESTART = 1

while RESTART == 1:
    try:
        print("Choisissez le type de conversion :")
        print("1. Pouce en cm")
        print("2. Cm en pouce")
        choix = int(input("Entrez votre choix (1 ou 2) : "))
    except ValueError:
        print("Veuillez entrer un nombre valide entre 1 et 2.")
        continue
    if choix == 1:
        try:
            pouce = float(input("Entrez la valeur en pouces : "))
            cm = pouce * POUCE_EN_CM
            print(f"{pouce} pouces équivalent à {cm} cm.")
        except ValueError:
            print("Veuillez entrer un nombre valide.")
            continue
    elif choix == 2:
        try:
            cm = float(input("Entrez la valeur en cm : "))
            pouce = cm * CM_EN_POUCE
            print(f"{cm} cm équivalent à {pouce} pouces.")
        except ValueError:
            print("Veuillez entrer un nombre valide.")
            continue
    else:
        print("Choix invalide. Veuillez entrer 1 ou 2.")
        continue

    try:
        RESTART = int(input("Voulez-vous recommencer ? (1 pour oui, 0 pour non) : "))
    except ValueError:
        print("Veuillez entrer un nombre valide.")
        continue
    if RESTART == 0:
        print("Au revoir !")
        break
    