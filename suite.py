def fibonacci(nombre):
    suite = [0,1]
    for i in range (2, nombre):
        liste= suite[i-1] + suite [i-2]
        suite.append(liste)
    return suite


print(fibonacci(6))

def def_fibonnacii(n):
    if n < 0: 
        return None 
    if n == 0: 
        return 0 
    if n == 1: 
        return 1 
    return def_fibonnacii(n-1) + def_fibonnacii(n-2) 
