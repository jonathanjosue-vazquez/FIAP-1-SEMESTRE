import random
numeros_aleatorios = []

for i in range (30):
    numero_aleatorio = random.randint(1, 50)
    numeros_aleatorios.append(numero_aleatorio)
print(numeros_aleatorios)
num_inteiro = int(input("Digite um número inteiro: "))

resultado = []

for i in numeros_aleatorios:
   resultado.append  (i * num_inteiro)

print(resultado)

