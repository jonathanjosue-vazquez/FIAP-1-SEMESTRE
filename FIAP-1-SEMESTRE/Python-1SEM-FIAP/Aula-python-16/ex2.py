lista_media = []
for i in range(10):
    numero = int(input(f"Informe 10 números inteiros: "))
    lista_media.append(numero)

soma = sum(lista_media)
media = soma / len(lista_media)

soma_pares = 0
for numero in lista_media:
    if numero % 2 ==0:
      soma_pares+=numero

print(f"A Média dos 10 números é {media}")
print(f"O somatório dos 10 números pares é {soma_pares}")