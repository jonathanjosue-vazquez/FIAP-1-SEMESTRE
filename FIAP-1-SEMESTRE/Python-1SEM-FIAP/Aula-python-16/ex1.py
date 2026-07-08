lista_par = []
lista_impar = []

for i in range(10):
    numero = int(input(f"Informe um número inteiro: "))

    if numero % 2 == 0:
        lista_par.append(numero)
    else:
        lista_impar.append(numero)

print("\n--- Resultados ---")
print(f"Números pares: {lista_par}")
print(f"Números ímpares: {lista_impar}")