#Exercice 1 : Gestion des températures Un dispositif biomédical enregistre
#la température corporelle d'un patient pendant six heures.
#Les températures enregistrées sont : temperatures = [36.8, 37.1, 37.5, 38.2, 37.9, 37.4] 
#➢ Travail demandé : 
#1. Afficher la liste des températures.
#2. Afficher la première et la dernière température. 
#3. Afficher la température enregistrée à la troisième heure.
#4. Ajouter une nouvelle température : 37.2.
#5. Modifier la deuxième température par 37.0. 
#6. Supprimer la température 38.2.
#7. Afficher le nombre de températures enregistrées.
#8. Calculer la température moyenne.
#9. Afficher la température maximale et minimale. 
#10. Afficher les températures supérieures à 37.5 °C. 
t = [36.8, 37.1, 37.5, 38.2, 37.9, 37.4] 
print(t)
print()
print(t[0],t[-1])
print()
print(t[2])
print()
t.append(37.2)
print(t)
print()
t.remove(37.1)
t[1]=37.0
print(t)
print()
t.remove(38.2)
print(t)
print()
print(len(t))
print()
print(sum(t)/len(t))
print()
print(max(t),min(t))
print()
for i in t:
    if i>37.5:
        print(i)