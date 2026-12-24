#4 TP 4 : Les dictionnaires (Dictionaries) 
# Exercice 1 : Fiche d'un patient Créer un dictionnaire représentant un patient 
# avec les informations suivantes : •
#  Identifiant : P001 Page 3 sur 6 • Nom : Ahmed • Âge : 25 • Taille : 1.75 m • Poids : 70.5 kg • Groupe sanguin : O+ Exemple de départ : patient = {"id": "P001","nom": "Ahmed","age": 25,"taille": 1.75,"poids": 70.5,    "groupe_sanguin": "O+"} 
# ➢ Travail demandé : 
# 1. Afficher le dictionnaire complet. 
# 2. Afficher le nom du patient.
# 3. Afficher son âge. 
# 4. Afficher son groupe sanguin. 
# 5. Modifier son poids à 72.0. 
# 6. Ajouter une clé "sexe" avec la valeur "M". 
# 7. Supprimer la clé "taille". 
# 8. Afficher toutes les clés. 
# 9. Afficher toutes les valeurs.
# 10. Parcourir le dictionnaire avec une boucle for. 
patient = {"id": "P001","nom": "Ahmed","age": 25,"taille": 1.75,"poids": 70.5,    "groupe_sanguin": "O+"} 
print(patient)
print(patient["nom"])
print(patient["age"])
print(patient["groupe_sanguin"])
patient["taille"]=72
print(patient)
patient.update({"sexe": "M"})
patient.pop("taille")
print(patient.keys())
print(patient.values())
print()
c=0
for i in patient:
    c=+1
print(c)


