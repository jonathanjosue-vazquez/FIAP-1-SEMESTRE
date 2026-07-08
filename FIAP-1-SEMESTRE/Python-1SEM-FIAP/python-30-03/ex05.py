numeroInt = int(input("Digite um número inteiro com 3 algarismos: "))

if 100 <= numeroInt < 1000:
    primeiro = numeroInt //100
    ultimo = numeroInt % 10

if primeiro == ultimo:
    print("O número é capicua")
else:
    print("O número não é capicua")