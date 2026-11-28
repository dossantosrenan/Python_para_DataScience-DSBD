try:
    numero_1 = float(input("Digite o primeiro número: ").replace(",", "."))
    operacao = input("Digite a operação (+, -, * ou /): ").strip()
    numero_2 = float(input("Digite o segundo número: ").replace(",", "."))

    if operacao == "+":
        resultado = numero_1 + numero_2
    elif operacao == "-":
        resultado = numero_1 - numero_2
    elif operacao == "*":
        resultado = numero_1 * numero_2
    elif operacao == "/":
        if numero_2 == 0:
            print("Erro: não é possível dividir por zero.")
        else:
            resultado = numero_1 / numero_2
    else:
        print("Erro: operação inválida.")

    if operacao in {"+", "-", "*"} or (operacao == "/" and numero_2 != 0):
        print(f"Resultado: {resultado:g}")
except ValueError:
    print("Erro: digite números válidos.")
