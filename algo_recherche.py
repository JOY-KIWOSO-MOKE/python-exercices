# Recherche linéaire 
def rechercher_indice(liste,nombres):
    taille= len(liste)
    nb_tour = 0
    for i in range(taille):
        nb_tour += 1 
        if liste[i] == nombres:
            return i 
        print(f"Operation effectué en {nb_tour} tours" )
    return None

 
def recherche_dichotomique(liste, nombres):
    taille= len(liste)
    nb_tours= 0
    debut = 0
    fin = taille - 1 
    milieu = (debut + fin) //2 
    while debut <= fin: 
        if nombres == liste[milieu]:
            return milieu 
        elif nombres > liste[milieu]:
            debut = milieu + 1
            milieu = (debut + fin) //2 
        else:
            fin = milieu - 1 
            milieu = (debut + fin) //2 
    print(f"Nombre de tours effectué en {nb_tours} tours")
    return None



import random 

ma_liste= []
for i in range(100):
    ma_liste.append(random.randint(0,50))

ma_liste.sort 
def recherche_dicho(liste, nombres, debut, fin):
    if debut > fin:
        return None 
    milieu = (debut + fin)// 2
    if liste[milieu] == nombres: 
        return milieu 
    elif nombres > liste[milieu]:
       return recherche_dicho(liste, nombres, milieu + 1, fin)
    else: 
       return recherche_dicho(liste, nombres, milieu -1)

