lista1 = []
lista2 = []

for i in range(10):
    numeros1 = int(input("Digite um número inteiro para a primeira lista: "))
    lista1.append(numeros1)
for i in range(10):
    numeros2 = int(input("Digite um número inteiro para a segunda lista: "))
    lista2.append(numeros2)
print(lista1)
print(lista2)

lista3 = []
for i in range(10):

 lista3.append(lista1[i])
 lista3.append(lista2[i])

print(lista3)
