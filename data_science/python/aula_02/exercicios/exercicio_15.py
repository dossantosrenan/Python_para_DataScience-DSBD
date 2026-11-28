try:
    temperatura = float(input("Digite a temperatura em °C: ").replace(",", "."))
    umidade = float(input("Digite a umidade em %: ").replace(",", "."))

    if temperatura > 35 and umidade < 30:
        print("ALERTA: temperatura alta e umidade baixa.")
    else:
        print("Condições dentro dos limites definidos.")
except ValueError:
    print("Erro: digite valores numéricos válidos.")
