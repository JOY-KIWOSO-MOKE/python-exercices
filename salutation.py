def saluer(nom,message="Bonjour"):
    print(message +"," + nom +"!")
# Ici le premier argument est definie mais pas le deuxieme ainsi le deuxieme prendra la valeur par defaut
saluer("Alice")
# Ici les 2 arguments sont donnés alors chaque argument prendra une valeur 
saluer("Bob","Bonsoir")
