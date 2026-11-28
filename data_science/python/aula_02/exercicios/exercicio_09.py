nome_maquina = input("Digite o nome da máquina: ").strip()

try:
    potencia = float(input("Digite a potência em kW: ").replace(",", "."))
    horas = float(input("Digite a quantidade de horas de funcionamento: ").replace(",", "."))

    if potencia < 0 or horas < 0:
        print("Erro: potência e horas não podem ser negativas.")
    else:
        consumo = potencia * horas

        if consumo < 100:
            classificacao = "Baixo consumo"
        elif consumo < 300:
            classificacao = "Consumo moderado"
        else:
            classificacao = "Alto consumo"

        print(f"Máquina: {nome_maquina}")
        print(f"Consumo: {consumo:.2f} kWh — {classificacao}.")
except ValueError:
    print("Erro: digite valores numéricos válidos.")
