#Escreva um programa que, dados tres numeros inteiros, imprima os numeros em ordem crescente

n1=int(input('Digite um numero:'))
n2=int(input('Digite outro numero:'))
n3=int(input('Digite outro numero:'))

if n1 <= n2 and n1 <= n3:
    if n2 <= n3:
        print((n1,n2,n3))
    else:
        print(n1,n3,n2)
elif n2 <= n1 and n2 <= n3:
    if n1 <= n3:
        print(n2,n3,n1)
    else:
        print(n2,n3,n1)

else:
    if n1 <= n2:
        print(n3,n2,n1)
    else:
        print(n3,n2,n1)               
