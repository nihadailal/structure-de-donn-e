#Exercice 3 : Comparaison des compétences techniques Deux groupes d'étudiants maîtrisent certaines technologies :
#  groupe_A = {"Python", "C", "SQL", "Git"}
#  groupe_B = {"Python", "Java", "SQL", "Linux"} 
# ➢ Travail demandé : 
# 1. Afficher les compétences communes. 
# 2. Afficher les compétences propres au groupe A. 
# 3. Afficher lese g compétences propres au groupe B. 
# 4. Afficher toutes les compétences disponibles. 
# 5. Vérifier si lroupe A possède toutes les compétences du groupe B. 
groupe_A = {"Python", "C", "SQL", "Git"}
groupe_B = {"Python", "Java", "SQL", "Linux"}
print(groupe_A.intersection(groupe_B))
print(groupe_A.difference(groupe_B))
print(groupe_B.difference(groupe_A))
print(groupe_B.union(groupe_A))
print(groupe_A.issuperset(groupe_B)) 
print()
for i in groupe_A:
    for j in groupe_B:
        c=0
        if i==j:
            c+=1
            if c==4:
                print("lroupe A possède toutes les compétences du groupe B")
            else:
                print("lroupe A  ne possède pas toutes les compétences du groupe B")


