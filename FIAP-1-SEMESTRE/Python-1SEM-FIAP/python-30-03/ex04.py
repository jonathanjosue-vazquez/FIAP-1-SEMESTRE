numeroInteiro = int(input("Digite um número inteiro maior do que zero e menor do que 1000: "))
if numeroInteiro <= 0 and numeroInteiro < 1000:
    print("Número inválido")

centena = numeroInteiro // 100
unidade = numeroInteiro % 10
dezena = (numeroInteiro % 100) // 10

soma = (centena + unidade + dezena)
print(f"A soma dos algarismos é {soma}")


