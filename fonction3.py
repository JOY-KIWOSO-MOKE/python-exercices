
def calcule_IMC(poids,taille):
    
    imc = poids/ (taille **2)
    return imc
poids = int(input("Saisir le poids: "))
taille = float(input("Saisir la taille: "))
print(calcule_IMC(67, 1.70))