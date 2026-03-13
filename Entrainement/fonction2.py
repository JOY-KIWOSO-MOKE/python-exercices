def max_deux ():
    nb1 = int(input("Entrez le premier nombre: "))
    nb2= int(input("Entrez le deuxieme nombre: "))
    if nb1 > nb2:
        print(f"le plus grand nombre est {nb1}")
    elif nb2 > nb1: 
        print(f"Le plus grand nombre est {nb2}")
    else:
        print("Incorrect entrez un nombre correct")
    return True
    

print(max_deux())
    
    