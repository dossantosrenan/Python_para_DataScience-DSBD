try:
    vendas_2022 = int(input("Digite a quantidade de vendas de 2022: "))
    vendas_2023 = int(input("Digite a quantidade de vendas de 2023: "))

    if vendas_2022 < 0 or vendas_2023 < 0:
        print("Erro: as quantidades de vendas não podem ser negativas.")
    elif vendas_2022 == 0:
        print("Não é possível calcular a variação percentual com vendas de 2022 iguais a zero.")
    else:
        variacao = (vendas_2023 - vendas_2022) / vendas_2022 * 100
        print(f"Variação das vendas: {variacao:.2f}%.")

        if variacao > 20:
            print("Sugestão: bonificação para o time de vendas.")
        elif variacao >= 2:
            print("Sugestão: pequena bonificação para o time de vendas.")
        elif variacao >= -10:
            print("Sugestão: planejar políticas de incentivo às vendas.")
        else:
            print("Sugestão: corte de gastos.")
except ValueError:
    print("Erro: digite quantidades inteiras válidas.")
