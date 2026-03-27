etudiants= [
    {"mat": "24FK572", "nom":"FATUMA K. Laura"}, 
    {"mat": "24KK114", "nom": "KAPIMO K. Gael"}, 
    {"mat": "24MK305", "nom": "MWABWE K. Dimerca"}, 
    {"mat": "24MK286", "nom": "MULENGU K. Andy"},
    {"mat": "24NW356", "nom": "NGOY W.Pierre"}, 
    {"mat": "24MM244", "nom": "MBUZA M. Vincent"},
]
def rechercher_nom(liste_etudiants, matricule):
    """ retourne le nom de l'etudiant qui a ce matricule et retourne None si l'etudiant n'est pas trouvé """
    for etu in liste_etudiants:
        if etu["mat"] == matricule:
            return etu["nom"]
    return None

matricule= input("Entrez votre matricule: ")

rechercher_nom(etudiants, matricule)
print(rechercher_nom(etudiants,matricule))