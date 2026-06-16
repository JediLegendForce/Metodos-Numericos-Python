print("----Metodo de biseccion")
f=input("Ingrese f(x)= ")

a=input("Ingrese de [a,b] a= ")
b=input("Ingrese de [a,b] b= ")

while a==b | a>b:
    print("Ingrese intervalos diferentes correctamente")
    a=input("Ingrese de [a,b] a= ")
    b=input("Ingrese de [a,b] b= ")

e=input("Ingrese el valor de tolerancia e= ")
while e < 0 | e > 1:
    print('Ingrese un valor de tolerancia entre 0 y 1')
    e=input("Ingrese el valor de tolerancia e= ")

#CHECKPOINT
fa=f(a)
fb=f(b)
p=0
fp=0

if(fa*fb<0):
    p=(a+b)/2
    fp=f(p)

    while(abs(fp) > e):
        fa=f(a)
        fb=f(b)
        
        if(fa*fp<0):
            b=p
        else:
            a=p
        
        p=(a+b)/2
        fp=f(p)
    
    else:
        print("No existe la solucion con el metodo de biseccion")

