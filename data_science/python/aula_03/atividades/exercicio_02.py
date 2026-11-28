"""Exercicio 2 - indicadores basicos da lista de vendas."""

vendas = [150, 350, 280, 500, 720]

if not vendas:
    raise ValueError("A lista de vendas nao pode estar vazia.")

total = sum(vendas)
media = total / len(vendas)

print(f"Vendas: {vendas}")
print(f"Valor total: R$ {total:.2f}")
print(f"Valor medio: R$ {media:.2f}")
print(f"Maior venda: R$ {max(vendas):.2f}")
print(f"Menor venda: R$ {min(vendas):.2f}")
