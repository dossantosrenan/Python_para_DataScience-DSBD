try:
    valor_compra = float(input("Digite o valor da compra: R$ ").replace(",", "."))
    cliente_vip = input("O cliente é VIP? (s/n): ").strip().lower()

    if valor_compra < 0:
        print("Erro: o valor da compra não pode ser negativo.")
    elif valor_compra > 500 or cliente_vip in {"s", "sim"}:
        desconto = valor_compra * 0.10
        total = valor_compra - desconto
        print(f"Desconto de 10%: R$ {desconto:.2f}")
        print(f"Total a pagar: R$ {total:.2f}")
    else:
        print("Sem desconto.")
        print(f"Total a pagar: R$ {valor_compra:.2f}")
except ValueError:
    print("Erro: digite um valor de compra válido.")
