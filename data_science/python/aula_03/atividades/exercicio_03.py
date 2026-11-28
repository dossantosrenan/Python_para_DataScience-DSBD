"""Exercicio 3 - identificar vendas que atingiram a meta."""

vendas = [150, 350, 280, 500, 720]
meta = 500
atingiram_meta = []
abaixo_da_meta = []

for valor in vendas:
    if valor >= meta:
        atingiram_meta.append(valor)
    else:
        abaixo_da_meta.append(valor)

quantidade_atingida = len(atingiram_meta)
percentual_atingido = quantidade_atingida / len(vendas) * 100 if vendas else 0

print(f"Vendas que atingiram a meta de R$ {meta:.2f}: {atingiram_meta}")
print(f"Vendas que nao atingiram a meta: {abaixo_da_meta}")
print(f"Quantidade que atingiu a meta: {quantidade_atingida}")
print(f"Percentual que atingiu a meta: {percentual_atingido:.1f}%")
