prova1 = float(input("Digite a nota da primeira prova: "))
prova2 = float(input("Digite a nota da segunda prova: "))
prova3 = float(input("Digite a nota da terceira prova: "))

media = (prova1 + prova2 + prova3 * 2) / 4

if media >= 6:
    print(f"O Aluno foi aprovado com uma média de {media}")
else:
    print(f"O Aluno foi repovado com uma média de {media}")