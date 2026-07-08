lista = []

for i in range(9):
    item = input("Digite um item: ")
    lista.append(item)

if lista == lista[::-1]:
    print("O item é um palíndromo")
else:
    print("O item não é um palíndromo")
