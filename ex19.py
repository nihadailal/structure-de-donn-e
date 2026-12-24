phrase = input("Saisir une phrase biomédicale : ")
print(phrase.upper())
print(phrase.lower())
print(len(phrase))
mots = phrase.split()
print(len(mots))
print(sum(1 for c in phrase.lower() if c in "aeiouyàâéèêëîïôùûü"))
for mot in mots:
    print(mot)
if mots:
    print(max(mots, key=len))