CustoFabrica = float(input("Informe o custo de fábrica de um carro: "))
PercentualFabrica = CustoFabrica * .28
PercentualImpostos = CustoFabrica * .45
CustoFinal = PercentualFabrica + PercentualImpostos


print(f"O Custo final ao consumidor é de {CustoFinal} reais ")