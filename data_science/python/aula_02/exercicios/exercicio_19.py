try:
    soma_notas = 0

    for aluno in range(1, 6):
        nota = float(input(f"Digite a nota do aluno {aluno}: ").replace(",", "."))
        soma_notas += nota

    media = soma_notas / 5
    print(f"Média da turma: {media:.2f}")
except ValueError:
    print("Erro: digite notas válidas.")