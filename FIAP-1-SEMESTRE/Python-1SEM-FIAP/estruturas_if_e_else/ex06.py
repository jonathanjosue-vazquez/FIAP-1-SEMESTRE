horas = int(input("Digite um valor inteiro para horas: "))
minutos = int(input("Digite um valor inteiro para minutos: "))

if horas > 24 or horas < 0:
    print("Horário inválido")
elif minutos < 59 or minutos < 0:
    print("Horas inválidos")
else:
    print("Horas Válidas")

print(f"As horas {horas}:{minutos}")