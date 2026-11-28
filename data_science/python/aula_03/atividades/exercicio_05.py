"""Exercicio 5 - cadastrar os dados de um produto em um dicionario."""

produto = {
    "codigo": input("Codigo do produto: ").strip(),
    "nome": input("Nome do produto: ").strip(),
    "categoria": input("Categoria: ").strip(),
    "preco_unitario": float(input("Preco unitario (R$): ")),
    "quantidade_estoque": int(input("Quantidade em estoque: ")),
}

print("\nProduto cadastrado:")
print(f"Codigo: {produto['codigo']}")
print(f"Nome: {produto['nome']}")
print(f"Categoria: {produto['categoria']}")
print(f"Preco unitario: R$ {produto['preco_unitario']:.2f}")
print(f"Quantidade em estoque: {produto['quantidade_estoque']}")
