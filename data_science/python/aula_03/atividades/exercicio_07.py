"""Exercicio 7 - calcular faturamento a partir de uma lista de vendas."""

vendas = [
    {"produto": "Sensor", "quantidade": 2, "preco_unitario": 150.00},
    {"produto": "Motor", "quantidade": 1, "preco_unitario": 850.00},
    {"produto": "Controlador", "quantidade": 3, "preco_unitario": 420.00},
]

faturamento_total = 0
quantidade_total = 0

for venda in vendas:
    valor_venda = venda["quantidade"] * venda["preco_unitario"]
    faturamento_total += valor_venda
    quantidade_total += venda["quantidade"]
    print(f"{venda['produto']}: venda de R$ {valor_venda:.2f}")

print(f"Faturamento total: R$ {faturamento_total:.2f}")
print(f"Quantidade total de produtos vendidos: {quantidade_total}")
