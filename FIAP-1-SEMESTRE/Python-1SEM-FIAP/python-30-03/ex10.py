print("1 = SOMA")
print("2 = SUBTRAÇÃO")
print("3 = MULTIPLICAÇÃO ")
print("4 = DIVISÃO")

opcao = int(input("Escolha uma das opções em cima: "))

a = float(input("Digite um número: "))
b = float(input("Digite outro número: "))

if opcao == 1:
    print(a + b)
elif opcao == 2:
    print(a - b)
elif opcao == 3:
    print(a * b)
elif opcao == 4:
    if b != 0:
        print(f"Resultado da divisão: {a / b}")
    else:
        print("Ocorreu uma divisão por zero")
else:
    print("Opção inválida")
