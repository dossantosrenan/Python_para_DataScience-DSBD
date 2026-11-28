nome_vendedor = input("Digite o nome do vendedor: ").strip()

try:
    meta = float(input("Digite a meta mensal: R$ ").replace(",", "."))
    total_vendido = float(input("Digite o total vendido: R$ ").replace(",", "."))

    if meta <= 0:
        print("Erro: a meta deve ser maior que zero.")
    elif total_vendido < 0:
        print("Erro: o valor vendido não pode ser negativo.")
    else:
        percentual = total_vendido / meta * 100

        if percentual < 80:
            situacao = "Abaixo da meta"
        elif percentual < 100:
            situacao = "Próximo da meta"
        elif percentual < 120:
            situacao = "Meta atingida"
        else:
            situacao = "Meta superada"

        print(f"Vendedor: {nome_vendedor}")
        print(f"Atingimento da meta: {percentual:.2f}% — {situacao}.")
except ValueError:
    print("Erro: digite valores monetários válidos.")
