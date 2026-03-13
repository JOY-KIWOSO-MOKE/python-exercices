def jusqu_a():
    nb= int(input("Entrez un nombre: "))
    c = 0
    tentative= 0
    while tentative < 3 and nb < 0:
        print("Impossible de compter car le nombtre est inferieur à 0, Vous avez 3 tentatives")
        nb= int(input("Entrez un nombre superieur à 0: "))
        tentative +=1
    print("Fin du programme!")
    
    if nb > 0 :
          for i in range(c,nb+1):
            print(i)
        
    

resultat = jusqu_a()
print(resultat)
        


