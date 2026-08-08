#Programme pour récupérer et afficher les infortmations sur une personne (nom+age)

#Ma fonction pour le faire

def recuperer_afficher_info(numero_personne):
	nom = input(" Nom de la personne : ")
	age = input(" Age de la personne : ")
	print(" la personne", numero_personne, "est", ":", nom, "\n et a ", age, "ans")


recuperer_afficher_info(1)
recuperer_afficher_info(2)
recuperer_afficher_info(3)
