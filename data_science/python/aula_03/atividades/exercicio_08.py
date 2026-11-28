"""Exercicio 8 - funcoes que retornam indicadores das vendas."""


def calcular_faturamento(vendas):
    return sum(
        venda["quantidade"] * venda["preco_unitario"]
        for venda in vendas
    )


def calcular_quantidade(vendas):
    return sum(venda["quantidade"] for venda in vendas)


def calcular_ticket_medio(vendas):
    if not vendas:
        return 0
    return calcular_faturamento(vendas) / len(vendas)


vendas = [
    {"produto": "Sensor", "quantidade": 2, "preco_unitario": 150.00},
    {"produto": "Motor", "quantidade": 1, "preco_unitario": 850.00},
    {"produto": "Controlador", "quantidade": 3, "preco_unitario": 420.00},
]

print(f"Faturamento: R$ {calcular_faturamento(vendas):.2f}")
print(f"Quantidade vendida: {calcular_quantidade(vendas)}")
print(f"Ticket medio por venda: R$ {calcular_ticket_medio(vendas):.2f}")
