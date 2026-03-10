def grande_valeur(nb1,nb2,nb3):
    if nb1>= nb2 and nb1 >= nb3:
        return nb1
    elif nb2>= nb1 and nb2 >= nb3:
        return nb2
    else:
        return nb3

print(grande_valeur(2,5,8))