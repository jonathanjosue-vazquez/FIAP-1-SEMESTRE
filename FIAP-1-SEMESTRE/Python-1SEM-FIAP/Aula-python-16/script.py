lista = []

cont = 0
for item in lista:
    if item % 2 ==0:
        cont+=1
print(f"Quantidade de pares: {lista}")
#--------------------------------------
lista= [4,6,8,3,2]
for indice in range(len(lista)):
    if lista[indice] % 2 ==0:
        lista[indice] = 0
print(lista)