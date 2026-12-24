#Exercice 1 : Informations d'un patient Un système biomédical stocke les informations de base d'un patient 
# dans un tuple :
# patient = ("P001", "Ahmed", 25, 1.75, 70.5) 
# Les informations représentent respectivement : identifiant, nom, âge, taille et poids.
#  ➢ Travail demandé : 
# 1. Afficher le tuple complet. 
# 2. Afficher l'identifiant du patient. 
# 3. Afficher le nom du patient. 
# 4. Afficher son âge.
# 5. Afficher sa taille et son poids. 
# 6. Afficher le nombre d'éléments du tuple. 
# 7. Vérifier si le nom "Ahmed" existe dans le tuple. 
# 8. Essayer de modifier l'âge du patient. Que constatez-vous ? 
patient = ("P001", "Ahmed", 25, 1.75, 70.5) 
print(patient)
print(patient[0])
print()
print(patient[1])
print()
print(patient[2])
print()
print(patient[3],patient[4])
print()
print(len(patient))
print()
if "Ahmed" in patient:
    print("Le nom 'Ahmed' existe dans le tuple.")
else:
    print("Le nom 'Ahmed' n'existe pas dans le tuple.")
print()
try:
    patient[2]=29
except TypeError:
    print("Un tuple est immuable : l'âge ne peut pas être modifié.")

