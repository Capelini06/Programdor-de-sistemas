class Usuario:
    def __init__(self, idade, peso, altura):
        self.idade = idade
        self.peso = peso
        self.altura = altura

    def imc(self):
        return self.peso / self.altura * self.altura

    def __str__(self):
        return f"IMC: {self.imc()}"

idade = int(input("Insira a sua idade:"))
peso = float(input("Insira a sua peso:"))
altura = float(input("Insira a sua altura:"))

usuario = Usuario(idade, peso, altura)

print(usuario)