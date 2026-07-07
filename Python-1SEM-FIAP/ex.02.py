produtos = 1250
caixas = 24

TotalCaixas = produtos//caixas
TotalProdutos = produtos % caixas
print(f"serão utilizadas {TotalCaixas} e sobrarão {TotalProdutos}")