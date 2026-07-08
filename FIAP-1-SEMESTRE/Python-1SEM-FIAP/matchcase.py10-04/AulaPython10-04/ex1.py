valortotal = float(input("Informe o valor total da compra efetuada: "))
cliente = input("Você é um ciente COMUM(c), FUNCIONARIO(f) ou VIP(v)?")

match cliente:
    case "c":
        print("Você não possui desconto por ser um cliente comum.")
    case "f":
        print(f"Você possui 10% de desconto por ser cliente funcionário: {valortotal*0.9}")
    case "v":
        print(f"Você possui 5% de desconto por ser cliente vip: {valortotal*0.5}")