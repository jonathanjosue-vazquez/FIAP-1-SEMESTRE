numero_inteiro = int(input("Informe um número inteiro: "))
divisores = []

for i in range(1, numero_inteiro, +1):
    if numero_inteiro % i ==0:
        divisores = divisores + [i]

print(f"Os divisores de {numero_inteiro} são {divisores}")