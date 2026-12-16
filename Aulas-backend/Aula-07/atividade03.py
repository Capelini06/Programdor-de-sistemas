class Produto:
    def __init__(self, nome, preco, quantidade):
        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade

    def valorTotal(self):
        return self.preco * self.quantidade

    def __str__(self):
        return f"Produto: {self.nome}   |   Valor total: {self.valorTotal()}"

nome = input("Insira o nome do produto: ")
preco = float(input("Insira o preco do produto: "))
quantidade = int(input("Insira a quantidade do produto: "))

produto = Produto(nome, preco, quantidade)

print(produto)