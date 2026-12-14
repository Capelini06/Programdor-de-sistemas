class Produto:
    def __init__(self, nome, preco, estoque, disponivel):
        self.nome = nome
        self.preco = preco
        self.estoque = estoque
        self.disponivel = disponivel

    @property
    def disponivel_texto(self):
        return "Disponivel" if self.disponivel else "Indisponivel"

    def __str__(self):
        return (f"Nome: {self.nome}\nPreço:{self.preco}\nEstoque: {self.estoque}\nDisponivel: {self.disponivel_texto}")

nome = input("Insira o nome do produto: ")
preco = float(input("Insira o preço do produto: "))
estoque = int(input("Insira o estoque do produto: "))

if(estoque > 0):
    disponivel = True
else:
    disponivel = False

disponivel = True if estoque > 0 else False

produto01 = Produto(nome, preco, estoque, disponivel)

print(produto01)