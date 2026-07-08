nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))

media = (nota1 * 2 + nota2 * 3 + nota3 * 5) / 10

if media < 4:
    print(f"O aluno está reprovado com {media} de média")
elif media>=4 or media < 6:
    print(f"O aluno está de recuperação com {media} de média")
elif media >= 6:
    print(f"O aluno está aprovado com {media} de média")