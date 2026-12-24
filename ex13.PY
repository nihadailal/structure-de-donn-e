
equipements = {"ECG001": "Fonctionnel", "IRM001": "En maintenance",
               "SCN001": "Fonctionnel", "ECH001": "Hors service"}
print(equipements)
print(equipements["IRM001"])
equipements["DEF001"] = "Fonctionnel"
equipements["ECH001"] = "En maintenance"
del equipements["SCN001"]
fonctionnels = [c for c, e in equipements.items() if e == "Fonctionnel"]
print(fonctionnels)
print(len(equipements))
print(len(fonctionnels))