try:
    variacao = float(input("Digite o percentual de variação da produção: ").replace(",", "."))

    if variacao > 0:
        print(f"Houve crescimento de {variacao:.2f}%.")
    elif variacao < 0:
        print(f"Houve decréscimo de {abs(variacao):.2f}%.")
    else:
        print("Não houve crescimento nem decréscimo.")
except ValueError:
    print("Erro: digite um percentual válido.")
