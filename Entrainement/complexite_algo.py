def est_liste_vide(liste):
    if len(liste) ==0:
        return True
    return False 

resultat= []
liste1= [1,2,3,5,7,"Salut"]
est_liste_vide(resultat)
est_liste_vide(liste1)
print(est_liste_vide(resultat))
print(est_liste_vide(liste1))
# Pas besoin d'utiliser une condition car lorsqu'on utilise une comparaison la reponse sera toujours un resultat booléen
