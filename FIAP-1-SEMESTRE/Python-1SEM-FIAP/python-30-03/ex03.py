nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))

if nota1>=0 and nota2 >= 0 and nota1 <=10 and nota2 <=10:
    print("As notas são válidas")
    media = (nota1 + nota2) / 2
    print(f"A média do aluno é de {media}")
else:
    print("As notas são inválidas")
