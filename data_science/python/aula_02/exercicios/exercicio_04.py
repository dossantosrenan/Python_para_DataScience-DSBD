try:
    preco_1 = float(input("Digite o preço do produto 1: R$ ").replace(",", "."))
    preco_2 = float(input("Digite o preço do produto 2: R$ ").replace(",", "."))
    preco_3 = float(input("Digite o preço do produto 3: R$ ").replace(",", "."))

    if preco_1 <= preco_2 and preco_1 <= preco_3:
        print(f"O produto 1 tem o menor preço: R$ {preco_1:.2f}")
    elif preco_2 <= preco_1 and preco_2 <= preco_3:
        print(f"O produto 2 tem o menor preço: R$ {preco_2:.2f}")
    else:
        print(f"O produto 3 tem o menor preço: R$ {preco_3:.2f}")
except ValueError:
    print("Erro: digite preços válidos.")
