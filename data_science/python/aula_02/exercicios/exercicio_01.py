try:
    numero_1 = float(input("Digite o primeiro número: ").replace(",", "."))
    numero_2 = float(input("Digite o segundo número: ").replace(",", "."))

    if numero_1 > numero_2:
        print(f"O maior número é {numero_1:g}.")
    elif numero_2 > numero_1:
        print(f"O maior número é {numero_2:g}.")
    else:
        print("Os números são iguais.")
except ValueError:
    print("Erro: digite números válidos.")
