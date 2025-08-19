print("Bienvenue sur cette petite calculatrice en Python")
print("Voici les opérateurs possibles : * / - +")


a = float(input("Veuillez entrer un chiffre: "))
operateur = input("Veuillez choisir un opérateur (* / - +): ")
b = float(input("Veuillez entrer un second chiffre: "))


if operateur == "*":
    resultat = a * b
elif operateur == "/":
    if b != 0:
        resultat = a / b
    else:
        resultat = "Erreur : division par zéro"
elif operateur == "-":
    resultat = a - b
elif operateur == "+":
    resultat = a + b
else:
    resultat = "Opérateur inconnu"

print("Résultat :", resultat)
