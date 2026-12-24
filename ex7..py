#Exercice 3 : Comparaison des mesures Deux appareils mesurent la fréquence cardiaque d'un patient :
#  appareil_1 = (72, 75, 78, 80) appareil_2 = (74, 76, 79, 82)
#  ➢ Travail demandé :
# 1. Comparer les deux tuples.
# 2. Créer un troisième tuple contenant toutes les mesures.
# 3. Afficher les mesures de l'appareil 1 et de l'appareil 2 séparément.
# 4. Calculer la moyenne des mesures de chaque appareil.
# 5. Déterminer quel appareil possède la moyenne la plus élevée.
appareil_1 = (72, 75, 78, 80) 
appareil_2 = (74, 76, 79, 82)
if sum(appareil_2)>sum(appareil_1):
    print("appareil_2 plus grand a appareil_1")
elif sum(appareil_2)>sum(appareil_1):
    print("appareil_1 plus petite aappareil_2")
else:
    print("appareil_1 et appareil_2 son egaux")
print()
t=()
appareil_1=list(appareil_1)
appareil_2=list(appareil_2)
t=list(t)
t.append(appareil_1+appareil_2)
t=tuple(t)
print(t)
print()
print(appareil_1)
print(appareil_2)
print()
M1 = sum(appareil_1) / len(appareil_1)
M2 = sum(appareil_2) / len(appareil_2)
print(M1)
print(M2)
print()
if M1>M2:
    print( "appareil possède la moyenne la plus élevée est appareil_1 ")
else:
    print("appareil possède la moyenne la plus élevée est appareil_2 ")
print()
