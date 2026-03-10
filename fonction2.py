def div_nombre(nb):
    a = nb // 100
    b = (nb%100)//10 
    c = (nb%100)%10
    somme = a + b + c
    return somme 
print(div_nombre(453))



    