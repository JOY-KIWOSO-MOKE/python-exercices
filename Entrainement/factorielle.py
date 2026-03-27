"""def factorielle(a):
    if a == 0:
        return 1
    return a * factorielle(a-1)
print(factorielle(1))
"""

def puissance(n):
    x = 1 
    for i in range(1,n):
        if n>=0:
            x *=i 
        return x 
    
print(puissance(5))