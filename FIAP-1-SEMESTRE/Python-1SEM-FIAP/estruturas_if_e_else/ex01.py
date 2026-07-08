n1 = float(input("Diite a primeira nota: "))
n2 = float(input("Digite a segunda nota: "))
n3 = float(input("Digite a terceira nota: "))

media = (n1+n2+n3) / 2

if media >= 6:
    print("Aluno Aprovado")
elif media <= 5:
    print("Aluno em Recuperação")
else:
    print("Aluno Reprovado")