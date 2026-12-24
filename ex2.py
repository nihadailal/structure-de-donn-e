#Exercice 2 : Gestion des mesures cardiaques Un appareil de surveillance enregistre les fréquences 
# cardiaques suivantes (en battements par minute) :
#  f = [72, 75, 80, 78, 85, 90, 76, 82] ➢ Travail demandé : 
# 1. Afficher toutes les fréquences. 
# 2. Ajouter une nouvelle mesure. 
# 3. Trier les fréquences par ordre croissant. 
# 4. Trier les fréquences par ordre décroissant. 
# 5. Compter le nombre de mesures égales à 80. 
# 6. Rechercher si la fréquence 90 existe dans la liste. 
# 7. Créer une nouvelle liste contenant uniquement les fréquences supérieures à 80. 
# 8. Calculer la moyenne des fréquences
f = [72, 75, 80, 78, 85, 90, 76, 82]
print(f)
print()
f.append(88)
print(f)
print()
f.sort()
print(f)
print()
f.sort(reverse=True)
print(f)
print()
n=0
for i in f:
    if i==80:
     n+=1
print(n)
print()
if 90 in f:
   print("La fréquence 90 existe dans la liste.")
else:
   print("La fréquence 90 n'existe pas dans la liste.")
print()
u=[]
for i in f:
   if i>80:
     u.append(i)
print(u)
print()
print(sum(f)/len(f))
