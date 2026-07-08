salario = int(input("Informe o salário: "))
prestaçao = int(input("Informe o valor da prestação do empréstimo: "))

if prestaçao > (salario * 0.2):
    print("Empréstimo não concedido")
else:
    print("Empréstimo concedido")