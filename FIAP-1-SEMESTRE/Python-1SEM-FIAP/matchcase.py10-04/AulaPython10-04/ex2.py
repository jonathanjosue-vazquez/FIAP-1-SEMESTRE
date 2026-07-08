numero = int(input("Digite um número: "))
print("1-DOBRO")
print("2-METADE")
print("3-10% DO NÚMERO")
opcao = int(input("Escolha uma opção acima: "))

match opcao:
    case 1:
        print(f"O dobro do seu número é {numero*2}")
    case 2:
        print(f"A metade do seu número é {numero/2}")
    case 3:
        print(f"10% do seu número é {numero*0.10}")
