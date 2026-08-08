import time

temps = 0

def attendre_temps(temps):
    while temps > 0:
        time.sleep(1)
        print("Temps restant : " + str(temps) + " secondes" + "\r", end="", flush=True)
        temps -= 1

def duree_cuisson():
    print("Veuillez entrer la durée de cuisson (uniquement le nombre) : \n")
    print("Oeufs à la coque : 3 minutes \n Oeufs mollets : 5 minutes \n Oeufs durs : 10 minutes \n")
    try:
        duree = int(input())
        if duree < 0:
            print("Veuillez entrer un nombre positif.")
            return duree_cuisson()
        return duree
    except ValueError:
        print("Veuillez entrer un nombre valide.")
        return duree_cuisson()