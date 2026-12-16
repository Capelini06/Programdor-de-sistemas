class Compra:
    def __init__(self, preco, percentual):
        self.preco = preco
        self.percentual = percentual

    def calcularDesconto(self):
        return self.preco - (self.preco * (self.percentual/100))

    def __str__(self):
        return f"Preço final: {self.calcularDesconto()}"

preco = float(input("Insira o preço: "))
percentual = float(input("Insira o percentual de desconto: "))

compra = Compra(preco, percentual)

print(compra)