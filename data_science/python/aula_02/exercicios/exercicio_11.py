nome_maquina = input("Digite o nome da máquina: ").strip()

try:
    temperatura = float(input("Digite a temperatura atual em °C: ").replace(",", "."))

    if temperatura < 40:
        estado = "Operação normal"
    elif temperatura < 60:
        estado = "Atenção"
    elif temperatura <= 80:
        estado = "Alerta de aquecimento"
    else:
        estado = "Temperatura crítica"

    print(f"Máquina: {nome_maquina}")
    print(f"Estado operacional: {estado}.")
    if temperatura > 80:
        print("ALERTA: verificar imediatamente a máquina!")
except ValueError:
    print("Erro: digite uma temperatura válida.")
