import random
num_aleatorios = []

for i in range(20):
    numero_sorteado = random.randint(1, 50)
    num_aleatorios.append(numero_sorteado)
print(num_aleatorios)

soma_aleatorios = sum(num_aleatorios)
print(f"O somatório de todos os números foi {soma_aleatorios}")

menor = min(num_aleatorios)
maior = max(num_aleatorios)

print(f"O maior número contido na lista é o {maior}")
print(f"O menor número contido na lista é o {menor}")


