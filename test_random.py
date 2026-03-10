import random
nombre_alea = random.randint(0,10)
print("Bienvenue sur mon jeu du hasard\n Devinez un nombre entre 0 et 10 ")

while nombre_user != nombre_alea:
    nombre_user = int(input("Devine le nombre généré: "))
    if nombre_user == nombre_alea: 
        print("Vous avez réussi 🎉🎉")
        break
    else: 
        print("Perdu😢")