class Voiture:
    def __init__(self, marque, model):
        self.__marque = marque
        self.__model = model

    def demarrer(self,km = 0):
        marque = self.__marque
        model = self.__model
        km += 30
        print(f"Le modèle {model} de marque {marque} a fait {km} kilomètre")

    def reculer(self, freine = 0):

        for i in range(freine, 0, -1):
            print(f"Le {self.__marque} recule de {i} km")

        print("La voiture est en arret !")



marque = input("Entre la marque de la voiture : ")
model = input("Entre le modèle de la voiture : ")

v1 = Voiture(marque, model)

v1.demarrer(20)
v1.reculer(10)

print(f"Marque : {v1._Voiture__marque}")
print(f"Modèle : {v1._Voiture__model}")

