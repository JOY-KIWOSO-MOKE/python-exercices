def tri_a_bulles(liste):
    taille = len(taille)

    # Parcourir la liste 
    for i in range(taille-1):
        # comparer les elements adjacents 
        if liste[i] > liste[i+1]:
            # Permuter
            temp = liste[i]
            liste[i]= liste[i+1]
            liste[i+1]= temp

def tri_a_bulles2(liste):
    taille = len(liste)
    nb_tour = 0


    for h in range(taille-1):
        nb_permutation = 0 
    # Parcourir la liste 
        for i in range(taille-1 -h):
        # comparer les elements adjacents 
         if liste[i] > liste[i+1]:
            # Permuter
            temp = liste[i]
            liste[i]= liste[i+1]
            liste[i+1]= temp
            nb_permutation += 1 
              #ceci est juste pour evaluer la fonction
        nb_tour +=1 
        if nb_permutation == 0:
            break

    print(f"Tri effectué en {nb_tour} tours")

nombres= [9,5,27,15,3,7,10]

print(tri_a_bulles2(nombres))

