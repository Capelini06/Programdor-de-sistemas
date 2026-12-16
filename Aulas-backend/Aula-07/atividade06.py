class Usuario:
    def __init__(self, nome, idade, email):
        self.nome = nome
        self.idade = idade
        self.email = email

    def __str__(self):
        return f"=====CADASTRO=====\nNome: {self.nome}\nIdade: {self.idade}\nEmail: {self.email}"

nome = input("Insira o seu nome: ")
idade = int(input("Insira a sua idade: "))
email = input("Insira o seu email: ")

usuario = Usuario(nome, idade, email)

print(usuario)