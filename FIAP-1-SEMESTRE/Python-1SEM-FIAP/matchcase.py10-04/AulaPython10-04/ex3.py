numero = int(input("Informe o número inteiro: "))

match numero % 3:
    case 0:
        print(f"O número {numero} é múltiplo de 3")
    case 1:
        print(f"O número {numero} não é múltiplo de 3")