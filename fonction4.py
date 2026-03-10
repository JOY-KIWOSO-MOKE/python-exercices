def fibonacci(n):
    a= 0
    b=1 
    suite = []
    for i in range(n):
        suite.append(a)
        a,b= b,a+b 
        return suite
    n = int(input("Combien de termes voulez vous ? "))
print("Suite de Fibonacci:",fibonacci(n))