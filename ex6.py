#Exercice 2 : Décomposition des données Un appareil ECG retourne les informations suivantes :
#  resultat = ("ECG001", "Patient A", 78, "Normal") 
# ➢ Travail demandé : 
# 1. Décomposer le tuple dans quatre variables. 
# 2. Afficher chaque variable séparément.
# 3. Échanger les valeurs de deux variables en utilisant une affectation multiple. 
# 4. Créer un nouveau tuple contenant l'identifiant, la fréquence et le résultat. 
# 5. Concaténer ce nouveau tuple avec un autre tuple contenant la date de mesure.
r = ("ECG001", "Patient A", 78, "Normal")
print("identifiant",r[0])
print("nom",r[1])
print("l’activité du cœur",r[2])
print("résultat",r[3])
print()
r=list(r)
r[2]=180
r[3]="Anormal"
print(r)
print()
tuple(r)
print()
n=()
n=r[:3]
print(n)
print()
d=(5.53,)
d=list(d)
n=list(n)
c=[]
c=d+n
c=tuple(c)
print(c)
