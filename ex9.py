#Exercice 2 : Détection des identifiants en double Un système enregistre
# les identifiants des équipements utilisés dans un laboratoire : 
# ID = ["EQ001","EQ002", "EQ003","EQ002","EQ004","EQ001","EQ005", "EQ003"]
# ➢ Travail demandé : 
# 1. Convertir la liste en ensemble.
# 2. Afficher les identifiants uniques. 
# 3. Déterminer le nombre d'identifiants uniques. 
# 4. Comparer le nombre d'éléments de la liste avec celui de l'ensemble. 
# 5. Identifier les identifiants apparaissant plusieurs fois.
ID = ["EQ001","EQ002", "EQ003","EQ002","EQ004","EQ001","EQ005", "EQ003"]
r=set(ID)
print(r)
print()
print(len(r))
print()
if len(ID)>len(r):  
    print("le nombre d'éléments de la liste plus grand que l'ensemble")
else:
    print("le nombre d'éléments de la liste plus petite que l'ensemble")
print()
# 5. Identifier les identifiants apparaissant plusieurs foi
for i in set(ID):
    if ID.count(i) > 1:
        print(i)
print()

