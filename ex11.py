# Exercice 3 : Suivi des constantes vitales
constantes = {
	"temperature": 37.2,
	"frequence_cardiaque": 78,
	"frequence_respiratoire": 16,
	"saturation_oxygene": 98,
}

# 1. Afficher toutes les constantes.
print(constantes)

# 2. Afficher la température.
print("Température :", constantes["temperature"])

# 3. Modifier la fréquence cardiaque à 82.
constantes["frequence_cardiaque"] = 82

# 4. Ajouter la pression artérielle.
constantes["pression_arterielle"] = "120/80"

# 5. Afficher toutes les clés et leurs valeurs.
for nom, valeur in constantes.items():
	print(f"{nom} : {valeur}")

# 6. Calculer la moyenne des valeurs numériques.
valeurs_numeriques = [valeur for valeur in constantes.values() if isinstance(valeur, (int, float))]
moyenne = sum(valeurs_numeriques) / len(valeurs_numeriques)
print("Moyenne des valeurs numériques :", moyenne)

# 7. Créer une liste contenant uniquement les noms des constantes.
noms_constantes = list(constantes.keys())
print("Noms des constantes :", noms_constantes)