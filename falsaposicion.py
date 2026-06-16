import numpy as np

print('-----METODO DE FALSA POSICION-----')
f = input("Ingrese f(x)= ")
a = float(input("Ingrese de [a,b] a= "))
b = float(input("Ingrese de [b,a] b= "))

while a > b or a == b:
    print('Ingrese correctamente el intervalo')
    print('Extremo inferior y luego superior')
    a = float(input("Ingrese de [a,b] a= "))
    b = float(input("Ingrese de [b,a] b= "))

e = float(input("Ingrese el valor de tolerancia e= "))

while e <= 0 or e >= 1:
    print('Error--ingrese un valor de tolerancia entre 0 y 1')
    e = float(input("Ingrese el valor de tolerancia e= "))

fa = f(a)
fb = f(b)
i = 0

if fa * fb < 0:
    p = ((a * f(b)) - (b * f(a))) / (f(b) - f(a))
    fp = f(p)
    A = np.zeros((3, 0))
    A = np.concatenate((A, np.array([[i], [fp], [p]])), axis=1)

    while abs(fp) > e:
        i += 1
        fa = f(a)
        fb = f(b)

        if fa * fp < 0:
            b = p
            p = ((a * f(b)) - (b * f(a))) / (f(b) - f(a))
            fp = f(p)
            A = np.concatenate((A, np.array([[i], [fp], [p]])), axis=1)
        else:
            a = p
            p = ((a * f(b)) - (b * f(a))) / (f(b) - f(a))
            fp = f(p)
            A = np.concatenate((A, np.array([[i], [fp], [p]])), axis=1)

    print('Soluciones')
    print("| %7s | %7s | %7s |" % ("i", "fp", "p"))
    print("|---------|---------|---------|")
    for i in range(A.shape[1]):
        print("| %7.0f | %.2e | %7.2f |" % (A[:, i]))

    print('Valor aproximado')
    print(p)
else:
    print('No se puede resolver por Falsa Posicion')
