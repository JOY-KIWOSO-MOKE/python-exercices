import random

def rechercher_indice_min(liste_nombres):
    """ retourne l'indice du plus petit nombtre de la liste """
    taille = len(liste_nombres)
    i_min = 0
    for i in range(1, taille):
        if liste_nombres[i] < liste_nombres [i_min]:
            i_min = i 
    return i_min
# Gnerer des nombres aléatoires de taille 10 compris entre 0 et 50

def generer_liste_alea(taille):
    liste= []
    for i in range(taille):
        liste.append(random.randint(0, 50))
    return liste 

nombres = generer_liste_alea(10)

def tri_selection(nombres):
    taille = len(nombres)
    # parcourir tous les elements
    for i in range(taille): # de 0 a 4
        # rechecher le plus petit des elements 
        i_min = i 
        for j in range(i + 1): # de 1 a 4
            if nombres[j] < nombres[i_min]:
                i_min = j 
        # permuter l'element du debut avec l'element min
        temp = nombres[i_min]
        nombres[i_min]= nombres[i]
        nombres[i]= temp

""" impleter la fonction suivante def tri_selection_recursive(nombres):
def tri_a_bulle_recursive(nombres) 

()

"""



    