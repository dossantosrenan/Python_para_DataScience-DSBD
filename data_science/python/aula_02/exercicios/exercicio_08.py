nome_cliente = input("Digite o nome do cliente: ").strip()

try:
    valor_compra = float(input("Digite o valor da compra: R$ ").replace(",", "."))

    if valor_compra < 0:
        print("Erro: o valor da compra não pode ser negativo.")
    else:
        if valor_compra < 100:
            desconto_percentual = 0
        elif valor_compra < 500:
            desconto_percentual = 5
        elif valor_compra < 1000:
            desconto_percentual = 10
        else:
            desconto_percentual = 15

        valor_desconto = valor_compra * desconto_percentual / 100
        total = valor_compra - valor_desconto
        print(f"Cliente: {nome_cliente}")
        print(f"Desconto: {desconto_percentual}% (R$ {valor_desconto:.2f})")
        print(f"Total a pagar: R$ {total:.2f}")
except ValueError:
    print("Erro: digite um valor de compra válido.")
