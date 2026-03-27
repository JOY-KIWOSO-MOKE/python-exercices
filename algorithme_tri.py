nombres= [5,8,3,10,9,3,15]


def rechercher_element(liste, element):
    """Recherche un element dans la liste retourne l'index si élément trouvé retourne non sinon"""
    taille = len(liste)
    # parcourir la liste d'element 
    for i in range(taille):
        if liste[i]== element:
            return i 
    return None 

def rechercher_element2(liste, element):
    taille = len(liste)
    if taille ==0: 
        return None 
    if liste[taille-1] == element:
        return taille-1 
    return rechercher_element2(liste[:-1], element)


rep = rechercher_element(nombres,3)
print(f"indice de 3 dans {nombres} = {rep}")
rep= rechercher_element2(nombres,3)
print(f"Indice de 3 dans {nombres}= {rep}")
