#Exercice 1 : Patients suivis par deux services Deux services hospitaliers suivent des patients : 
# service_A = {"P001", "P002", "P003", "P004", "P005"} service_B = {"P003", "P004", "P006", "P007"}
#  ➢ Travail demandé :
# 1. Afficher les patients du service A.
# 2. Afficher les patients du service B.
# 3. Identifier les patients suivis par les deux services. 
# 4. Identifier les patients suivis uniquement par le service A.
# 5. Identifier les patients suivis uniquement par le service B. 
# 6. Identifier tous les patients suivis par au moins un des deux services.
# 7. Calculer le nombre total de patients distincts. 
service_A = {"P001", "P002", "P003", "P004", "P005"}
service_B = {"P003", "P004", "P006", "P007"}
print(service_A)
print(service_B)
print()
print(service_A.intersection(service_B))
print(service_A. difference(service_B))
print(service_A.union(service_B))
print()
print(len(service_A.union(service_B)))
print()

