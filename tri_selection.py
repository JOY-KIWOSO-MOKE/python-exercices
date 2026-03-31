def tri_selection(tableau):
   n= len(tableau)

   for i in range(n-1):
      indice_min = i
      for j in range(j+1, n):
            if tableau[j] < tableau[indice_min]:
                indice_min = j
      if indice_min != i:
          temp = tableau[i]
          tableau[i]= tableau[indice_min]
          tableau[indice_min]= temp 
    

   return tableau
  
    
"""
def inverser_liste(Liste): 
    if len(Liste) <= 1: 
        return Liste 
    return inverser_liste(Liste([1:]) + )
""" 
def inverser_2(L):
    petit = 0
    grand = len(L) - 1 
    while petit < grand: 
        temp = L[petit]
        L[petit]= L[grand]
        L[grand] = temp 

        grand = grand - 1
        petit = petit - 1 
    return L 
print(inverser_2([3, 5, 9, 4, 12]))



         

      
      
