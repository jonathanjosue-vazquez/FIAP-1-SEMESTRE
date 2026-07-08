maior = None
menor = None
print("Digite 10 números inteiros: ")
for i in range(1, 11):
    numero = int(input(f"{i}º número: "))
    if maior is None and menor is None:
        maior = numero
        menor = numero
    else:
        if numero > maior:
            maior = numero

        if numero < menor:
            menor = numero

    print("-" * 30)
    print(f"O maior número digitado foi: {maior}")
    print(f"O menor número digitado foi: {menor}")