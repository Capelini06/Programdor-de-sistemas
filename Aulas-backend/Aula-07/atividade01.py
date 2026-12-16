class Usuario:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade
    
    def __str__(self):
        return f"Nome: {self.nome}  |   Idade: {self.idade}"

nome = input("Insira o seu nome: ")
idade = int(input("Insira a sua idade: "))

usuario = Usuario(nome, idade)

print(usuario)