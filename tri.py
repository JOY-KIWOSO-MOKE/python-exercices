def tri_selection(nombres):
    taille = len(nombres)
    # parcourir tous les elements
    for i in range(taille): # de 0 a 4
        # rechecher le plus petit des elements 
        i_min = 0 
        for j in range(i + 1): # de 1 a 4
            if nombres[j] < nombres[i_min]:
                i_min = j 
        # permuter l'element du debut avec l'element min
        temp = nombres[i_min]
        nombres[i_min]= nombres[i]
        nombres[i]= temp
