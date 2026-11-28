try:
    soma_temperaturas = 0
    maquinas_acima_limite = 0

    for maquina in range(1, 11):
        temperatura = float(
            input(f"Digite a temperatura da máquina {maquina}: ").replace(",", ".")
        )
        soma_temperaturas += temperatura

        if temperatura > 80:
            maquinas_acima_limite += 1

    media = soma_temperaturas / 10
    print(f"Máquinas acima de 80 °C: {maquinas_acima_limite}")
    print(f"Temperatura média: {media:.2f} °C")
except ValueError:
    print("Erro: digite temperaturas válidas.")