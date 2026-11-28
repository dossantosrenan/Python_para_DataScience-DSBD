try:
    preco_1 = float(input("Digite o preço médio do primeiro ano: R$ ").replace(",", "."))
    preco_2 = float(input("Digite o preço médio do segundo ano: R$ ").replace(",", "."))
    preco_3 = float(input("Digite o preço médio do terceiro ano: R$ ").replace(",", "."))

    maior_preco = preco_1
    menor_preco = preco_1

    if preco_2 > maior_preco:
        maior_preco = preco_2
    if preco_3 > maior_preco:
        maior_preco = preco_3

    if preco_2 < menor_preco:
        menor_preco = preco_2
    if preco_3 < menor_preco:
        menor_preco = preco_3

    print(f"Maior preço: R$ {maior_preco:.2f}")
    print(f"Menor preço: R$ {menor_preco:.2f}")
except ValueError:
    print("Erro: digite preços válidos.")
