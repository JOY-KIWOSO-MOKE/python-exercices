def plus_petit():
    nbr1 = int(input( "veuillez entrez un nombre: "))
    nbr2 = int(input( "veuillez entrez un nombre: "))
    if nbr1>nbr2:
        print(nbr2)
    else:
        print(nbr1)
     
def multiplication(nbr):
    for i in range(0,11):
        print(f"{i} x {nbr} = {i*nbr}")
