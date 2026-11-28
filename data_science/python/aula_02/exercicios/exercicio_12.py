try:
    temperatura = float(input("Digite a temperatura em °C: ").replace(",", "."))
    vibracao = float(input("Digite a vibração em mm/s: ").replace(",", "."))

    if temperatura > 80 or vibracao > 15:
        print("ALERTA: limite de temperatura ou vibração ultrapassado.")
    else:
        print("Condições dentro dos limites.")
except ValueError:
    print("Erro: digite valores numéricos válidos.")
