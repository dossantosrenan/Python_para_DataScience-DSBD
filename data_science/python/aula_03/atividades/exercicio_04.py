"""Exercicio 4 - selecionar uma categoria armazenada em uma tupla."""

categorias = (
    "Sensores",
    "Motores eletricos",
    "Controladores industriais",
    "Inversores de frequencia",
    "Equipamentos de automacao",
)

print("Categorias disponiveis:")
for indice, categoria in enumerate(categorias):
    print(f"{indice}: {categoria}")

try:
    indice_escolhido = int(input("Digite o indice da categoria (0 a 4): "))
except ValueError:
    print("Entrada invalida: informe um numero inteiro.")
else:
    if 0 <= indice_escolhido < len(categorias):
        print(f"Categoria selecionada: {categorias[indice_escolhido]}")
    else:
        print(f"Indice invalido. Escolha um valor de 0 a {len(categorias) - 1}.")
