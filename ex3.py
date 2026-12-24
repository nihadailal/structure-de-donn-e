#xercice 3 : Gestion des équipements biomédicaux Un laboratoire
#  possède les équipements suivants : 
# equip = ["ECG", "IRM", "Scanner", "Échographe", "Moniteur multiparamétrique"] 
# ➢ Travail demandé : 
# 1. Afficher tous les équipements. 
# 2. Ajouter un équipement : "Défibrillateur". 
# 3. Supprimer "Scanner". 
# 4. Vérifier si "ECG" existe dans la liste. 
# 5. Afficher les équipements dont le nom contient plus de 8 caractères.
# 6. Afficher le nombre total d'équipements.
# 7. Copier la liste dans une nouvelle variable. 
# 8. Afficher les deux listes. 
e = ["ECG", "IRM", "Scanner", "Échographe", "Moniteur multiparamétrique"]
print(e)
print()
e.append("Défibrillateur")
print(e)
print()
e.remove("Scanner")
print(e)
print()
if "ECG" in e:
    print("L'équipement ECG existe dans la liste.")
else:
    print("L'équipement ECG n'existe pas dans la liste.")
print()
for i in e:
    if len(i)>8:
         print(i)
print()
print(len(e))
print()
c=e.copy()
print(c)
print()
print(e)
