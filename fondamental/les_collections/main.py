#les collections en python

#Les tuples

# personne = ("Thierry", "Gravelaine")
# print(personne[0]) #affiche le prénom
# print(personne[1]) #affiche le nom

# print("-------------------")

# print(*personne) #affiche le prénom et le nom

# Ma liste
noms = []

while True:
    nom = input("Entrez un nom  : ")
    # if nom.lower() == 'exit':
    #     break
    # if nom is None or nom == "":
    #     break
    # noms.append(nom)

    if not nom: 
        break
    noms.append(nom)

noms.sort()  # Trie la liste par ordre alphabétique
print("Liste des noms :")
for nom in noms:
    print(f"- {nom}")