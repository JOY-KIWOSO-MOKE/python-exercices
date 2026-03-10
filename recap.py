def max_list(liste):
    #Cherche et retourne la valeur maximale de la liste 
    #Exemple: max_liste([3,9,7,5]) retourne 9 
    max_nb = liste[0] # considere le 1er nombre comme max 
    #  Parcourir et Comparer le premier nombre avec le reste de la liste 
    for nb in liste:
        #Si un nombre est superieur à max_nb remplacer par max_nb 
        if nb > max_nb: 
            max_nb = nb 
#Retourner max_nb 
    return max_nb
nombres = [3,9,7,5]
maximum = max_list(nombres) # Appel de la fonction 
print(f"Le max de {nombres} vaut {maximum}")