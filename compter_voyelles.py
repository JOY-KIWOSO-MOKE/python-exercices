def compter_voyelles(mot):
    voyelle = "aeiouy"
    nb_voy = 0
    for i in range(len(mot)):
        if mot[i] in voyelle:
            nb_voy += 1
    return nb_voy 

mot = "algorithme"
print(compter_voyelles(mot))