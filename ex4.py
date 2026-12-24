#Exercice 4 : Analyse de plusieurs mesures On dispose de deux listes contenant les mesures de deux 
# patients : 
#patient_A = [36.8, 37.2, 37.0, 36.9]
#patient_B = [37.1, 38.0, 37.5, 37.3] 
# ➢ Travail demandé : 
# 1. Fusionner les deux listes.
# 2. Calculer la moyenne des mesures des deux patients. 
# 3. Trouver la valeur maximale.
# 4. Trouver la valeur minimale. 
# 5. Afficher les mesures supérieures à 37.5. 
# 6. Créer une nouvelle liste contenant les mesures des deux patients triés par ordre croissant. 
patient_A = [36.8, 37.2, 37.0, 36.9]
patient_B = [37.1, 38.0, 37.5, 37.3] 
print(patient_A + patient_B)
print()
moyenne=(sum(patient_A + patient_B)/len(patient_A + patient_B))
print(moyenne)
print()
print(max(patient_A + patient_B))
print()
print(min(patient_A+ patient_B))
print()
for i in patient_A + patient_B:
    if i > 37.5:
        print(i)
print()
l=[]
for i in patient_A + patient_B:
    l.append(i)
l.sort()
print(l)
