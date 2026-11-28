"""Exercicio 9 - identificar o registro de maior valor financeiro."""


def identificar_maior_venda(vendas):
    if not vendas:
        raise ValueError("A lista de vendas nao pode estar vazia.")

    maior_venda = max(
        vendas,
        key=lambda venda: venda["quantidade"] * venda["preco_unitario"],
    )
    valor_total = maior_venda["quantidade"] * maior_venda["preco_unitario"]
    return maior_venda["produto"], valor_total


vendas = [
    {"produto": "Sensor", "quantidade": 2, "preco_unitario": 150.00},
    {"produto": "Motor", "quantidade": 1, "preco_unitario": 850.00},
    {"produto": "Controlador", "quantidade": 3, "preco_unitario": 420.00},
]

produto, valor = identificar_maior_venda(vendas)
print(f"Maior venda: {produto}, no valor de R$ {valor:.2f}")
