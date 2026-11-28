"""Exercicio 1 - cadastro de cinco vendas.

Material de apoio: compreenda e adapte o exemplo antes de utilizá-lo.
"""

vendas = []

for numero in range(1, 10):
    valor = float(input(f"Digite o valor da venda {numero}: R$ "))
    vendas.append(valor)

print("\nVendas cadastradas:")
for numero, valor in enumerate(vendas, start=1):
    print(f"Venda {numero}: R$ {valor:.2f}")

print(f"Quantidade de vendas: {len(vendas)}")
print("Agora eu aprendi")
