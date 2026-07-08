precos = {
    1: 25.00, # Picanha
    2: 20.00, # Lasanha
    3: 20.00, # Strogonoff
    4: 15.00, # Bife Acebolado
    5: 5.00   # Pão com ovo
}

print("1-PICANHA")
print("2-LASANHA")
print("3-STROGONOFF")
print("4-BIFE ACEBOLADO")
print("5-PÃO COM OVO")

codigo = int(input("\nInforme o código do seu prato: "))

valor_prato = precos.get(codigo, 0)

if valor_prato == 0:
    print("Código inválido!")
else:
    print(f"O valor base é: R${valor_prato:.2f}")

    taxa_opcao = int(input("Deseja adicionar uma taxa de 10% de serviço? (1-SIM / 2-NÃO): "))

    if taxa_opcao == 1:
        total = valor_prato * 1.10
        print(f"O valor total com a taxa é de R${total:.2f}")
    else:
        print(f"TOTAL: R${valor_prato:.2f}")