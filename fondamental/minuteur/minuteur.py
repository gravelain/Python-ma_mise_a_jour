import time

COMMENCER_CUISSON = 1


def cuisson(nom_oeuf, temps_minutes):

    print(f"\nLa cuisson {nom_oeuf} démarre :\n")

    temps = temps_minutes * 60

    while temps > 0:

        time.sleep(1)
        print(".", end="", flush=True)

        temps -= 1

        if temps % 10 == 0:

            minutes = temps // 60
            secondes = temps % 60

            print(f"\nTemps restant : {minutes}:{secondes:02d}")

    print(f"\n\nLa cuisson {nom_oeuf} est terminée !\n")


while COMMENCER_CUISSON == 1:

    TEMPS_OEUF_A_COQUE = 3
    TEMPS_OEUF_MOLLET = 6
    TEMPS_OEUF_DUR = 9

    print("\nBienvenue dans mon programme minuteur qui affiche le temps de cuisson")
    print("Au menu nous avons :\n")
    print("1 - Oeufs à la coque : 3 minutes")
    print("2 - Oeufs mollets : 6 minutes")
    print("3 - Oeufs durs : 9 minutes")

    test_nombre = 1

    while test_nombre == 1:

        try:

            choix_oeuf = int(input("\nEntrez le numéro de votre choix (1, 2 ou 3)\nVotre numéro ? "))

            if choix_oeuf > 0 and choix_oeuf < 4:
                test_nombre = 0

            else:
                print("\nAttention : Vous devez entrer un nombre entre 1 et 3.")

        except ValueError:

            print("\nVous devez entrer un nombre.")

    if choix_oeuf == 1:

        cuisson("Oeufs à la coque", TEMPS_OEUF_A_COQUE)

    elif choix_oeuf == 2:

        cuisson("Oeufs mollets", TEMPS_OEUF_MOLLET)

    else:

        cuisson("Oeufs durs", TEMPS_OEUF_DUR)

    reprendre = 1

    while reprendre == 1:

        restart = input("\nVoulez-vous recommencer la cuisson ? (oui/non) : ")

        if restart.lower() == "oui":

            reprendre = 0
            COMMENCER_CUISSON = 1

        elif restart.lower() == "non":

            reprendre = 0
            COMMENCER_CUISSON = 0

            print("\nAu revoir !")

        else:

            print("\nAttention : Il faut répondre uniquement par oui ou non !")

print("\nMerci d'avoir utilisé mon programme minuteur !")