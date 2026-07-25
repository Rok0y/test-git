import chiffre

print("Hello, World! Ce matin on va faire des maths")


print("le premier chiffre est :", chiffre.chiffre1)
print("le deuxième chiffre est :", chiffre.chiffre2)
resultat = 0
resultat = chiffre.chiffre1 + chiffre.chiffre2
print("Le résultat de l'addition est:", resultat)


if resultat > 10: 
    print("Le résultat est supérieur à 10.")