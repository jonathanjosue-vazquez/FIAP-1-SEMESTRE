print("1-soma")
print("2-subtração")
print("3-multiplicação")
print("4-divisão")
opcao = int(input("Escolha uma das opções acima: "))

a = float(input("Informe o primeiro número: "))
b = float(input("Informe o segundo número: "))

match opcao:
    case 1:
        print(f"Resultado da soma: {a+b}")
    case 2:
        print(f"Resultado da subtração: {a-b}")
    case 3:
        print(f"Resultado da multiplicação: {a*b}")
    case 4:
        if b!= 0:
            print(f"Resultado da divisão: {a/b}")
        else:
            print("ERRO, não é possível realizar essa operação")
    case _:
        print("Opção inválida.")