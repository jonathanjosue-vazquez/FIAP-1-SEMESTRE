print("1-LINUX")
print("2-BANCO DE DADOS")
print("3-WINDOWS SERVER")
print("4-LÓGICA E PROGRAMAÇÃO")

codigo = int(input("Informe o código da palestra do evento: "))

match codigo:
    case 1:
        print("O evento será realizado no auditório 1")
    case 2:
        print("O evento será realizado no auditório 2")
    case 3:
        print("O evento será realizado no auditório 3")
    case 4:
        print("O evento será realizado no auditório principal")


