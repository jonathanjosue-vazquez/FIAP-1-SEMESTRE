Segundos = int(input("Informe um tempo em segundos: "))
Minutos = (Segundos % 3600) // 60
Horas = Segundos // 3600
resto = Segundos % 60

print(f"o valor em {Segundos} segundos equivale a tantas {Horas} horas e tantos {Minutos} minutos e total de {resto} segundos")
