"""Exercicio 6 - cadastrar tres vendas como lista de dicionarios."""

vendas = []

for numero in range(1, 4):
    print(f"\nDados da venda {numero}:")
    venda = {
        "produto": input("Nome do produto: ").strip(),
        "quantidade": int(input("Quantidade vendida: ")),
        "preco_unitario": float(input("Preco unitario (R$): ")),
    }
    vendas.append(venda)

print("\nVendas cadastradas:")
for numero, venda in enumerate(vendas, start=1):
    print(
        f"{numero}. {venda['produto']} - "
        f"{venda['quantidade']} unidade(s) a "
        f"R$ {venda['preco_unitario']:.2f} cada"
    )
