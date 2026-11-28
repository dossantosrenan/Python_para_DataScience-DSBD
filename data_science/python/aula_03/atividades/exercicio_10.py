"""Exercicio 10 - relatorio gerencial das vendas."""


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


def identificar_maior_venda(vendas):
    if not vendas:
        raise ValueError("A lista de vendas nao pode estar vazia.")

    venda = max(
        vendas,
        key=lambda item: item["quantidade"] * item["preco_unitario"],
    )
    valor = venda["quantidade"] * venda["preco_unitario"]
    return venda["produto"], valor


vendas = [
    {"produto": "Sensor", "quantidade": 2, "preco_unitario": 150.00},
    {"produto": "Motor", "quantidade": 1, "preco_unitario": 850.00},
    {"produto": "Controlador", "quantidade": 3, "preco_unitario": 420.00},
]

produto_maior_venda, valor_maior_venda = identificar_maior_venda(vendas)

print("RELATORIO GERENCIAL")
print(f"Quantidade de vendas realizadas: {len(vendas)}")
print(f"Quantidade total de produtos vendidos: {calcular_quantidade(vendas)}")
print(f"Faturamento total: R$ {calcular_faturamento(vendas):.2f}")
print(f"Ticket medio por venda: R$ {calcular_ticket_medio(vendas):.2f}")
print(f"Produto da maior venda: {produto_maior_venda}")
print(f"Valor da maior venda: R$ {valor_maior_venda:.2f}")
