try:
    litros = float(input("Digite a quantidade de litros: ").replace(",", "."))
    combustivel = input(
        "Digite o tipo de combustível (E para etanol, D para diesel, G para gasolina): "
    ).strip().upper()

    if litros <= 0:
        print("Erro: a quantidade de litros deve ser maior que zero.")
    elif combustivel == "E":
        preco_litro = 1.70
        desconto_percentual = 4 if litros >= 15 else 3
    elif combustivel == "D":
        preco_litro = 2.00
        desconto_percentual = 5 if litros >= 15 else 3
    elif combustivel == "G":
        preco_litro = 4.50
        desconto_percentual = 3 if litros >= 20 else 0
    else:
        print("Erro: tipo de combustível inválido.")

    if litros > 0 and combustivel in {"E", "D", "G"}:
        valor_bruto = preco_litro * litros
        valor_desconto = valor_bruto * desconto_percentual / 100
        valor_pagar = valor_bruto - valor_desconto

        print(f"Valor do desconto: R$ {valor_desconto:.2f}")
        print(f"Valor a pagar: R$ {valor_pagar:.2f}")
except ValueError:
    print("Erro: digite uma quantidade de litros válida.")
