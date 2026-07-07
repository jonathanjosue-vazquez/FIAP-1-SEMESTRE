VotosBrancos = int(input("Informe o valor total de votos brancos: "))
VotosNulos = int(input("Informe o valor total de votos nulos: "))
VotosVálidos = int(input("Informe o valor total de votos válidos: "))

TotalVotos = VotosBrancos+VotosNulos+VotosVálidos
print(f" {(VotosBrancos/TotalVotos) *100:2f} % são votos brancos, {(VotosVálidos/TotalVotos) *100:2f} % são votos válidos, {(VotosNulos/TotalVotos) *100:2f}% são votos nulos")