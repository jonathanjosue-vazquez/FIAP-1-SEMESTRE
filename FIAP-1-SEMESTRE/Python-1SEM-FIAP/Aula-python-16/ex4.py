lista_nomes = []
lista_idades = []

for i in range(10):
    nomes = input("Informe o nome de 10 pessoas: ")
    lista_nomes.append(nomes)
    idades = int(input("Informe a idade dessas 10 pessoas: "))
    lista_idades.append(idades)
    if idades >= 18:
        print(f"As pessoas maiores de 18 são ({nomes})")
