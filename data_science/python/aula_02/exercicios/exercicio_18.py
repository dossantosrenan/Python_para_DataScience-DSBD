try:
    soma = 0

    for contador in range(1, 11):
        numero = float(input(f"Digite o {contador}º número: ").replace(",", "."))
        soma += numero

    print(f"Soma total: {soma:g}")
except ValueError:
    print("Erro: digite números válidos.")