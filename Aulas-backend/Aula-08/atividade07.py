class Compra:
    def __init__(self, valor, qta):
        self.valor = valor
        self.qta = qta

    def total(self):
        return self.valor * self.qta

    def desconto(self):
        if self.total() >= 500:
            return self.total() - (self.total()*(15/100))
        elif self.total() >= 200:
            return self.total() - (self.total()*(10/100))
        else:
            return self.total()

    def cupom(self, cupom):
        if cupom == "BEMVINDO":
            return self.desconto() - (self.desconto()*(5/100))
        elif cupom == "VIP":
            return self.desconto() - (self.desconto()*(10/100))
        else:
            print("Cupom invalido!")
            return self.desconto()

    def __str__(self):
        return f"Valor total: {self.cupom(self.codigo):.2f}"

valor = float(input("Valor: "))
qta = int(input("Quantidade: "))

compra = Compra(valor, qta)
compra.codigo = input("Insira um cupom de desconto: ")

print(compra)
