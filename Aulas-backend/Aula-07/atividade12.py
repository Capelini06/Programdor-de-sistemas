class Numero:
    def __init__(self, valor):
        self.valor =valor

    def parImpar(self):
        validacao = "Par" if self.valor%2==0 else "Impar"
        return validacao

    def __str__(self):
        return f"O numero é {self.parImpar()}"

valor = int(input("Numero: "))

num = Numero(valor)

print(num)