class Usuario:
    def __init__(self, nome, idade, email):
        self.nome = nome
        self.idade = idade
        self.email = email
    def __str__(self):
        return (f"Nome: {self.nome}\nIdade: {self.idade} \nEmail: {self.email}")

print("===========CADASTRO===========")
nome = input("Insira o seu nome: ")
idade = input("Insira a sua idade: ")
email = input("Insira o seu email: ")

usuario01 = Usuario(nome, idade, email)

print(usuario01)