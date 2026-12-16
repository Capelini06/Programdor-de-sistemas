class Conversao:
    def __init__(self, reais, cotacao):
        self.reais = reais
        self.cotacao = cotacao

    def converter(self):
        return self.reais / self.cotacao

    def __str__(self):
        return f"Valor em dolar: {self.converter():.2f}"

reais = float(input("Reais: "))
cotacao = float(input("Cotação: "))

conv = Conversao(reais, cotacao)

print(conv)