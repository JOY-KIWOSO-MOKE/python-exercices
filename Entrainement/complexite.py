"""nombre = int(input("Entrez le nombre: "))
 
somme = 0 

for i in range(nombre+1):
    somme = i + somme
    print(somme)
""" 
import time 
def somme1(nb):
    debut = time.time() # chrono 
    #traitement 
    s = 0 
    for i in range (nb + 1 ):
         s += i 
    print("Somme1 =",s)

    fin = time.time() # Fin du chrono 

    duree = round(fin - debut, 5) 
    print(f"Traitement effectué en {duree} sec")


nombre= int(input("Veuillez entrer un nombre: "))
somme1(nombre) 