N = int(input("Digite um número: "))

divisores = 0

for i in range(1, N + 1):
    if N % i == 0:
        divisores += 1

if divisores == 2:
    print(f"{N} é um número primo.")
else:
    print(f"{N} não é um número primo.")