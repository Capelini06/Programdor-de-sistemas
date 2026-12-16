class Usuario:
    def __init__(self, nome, cidade, profissao):
        self.nome = nome
        self.cidade = cidade
        self.profissao = profissao

    def __str__(self):
        return f"Nome: {self.nome}   |   Cidade: {self.cidade}    |   Profisão:  {self.profissao}"

nome = input("Insira o seu nome: ")
cidade = input("Insira a sua cidade: ")
profissao = input("Insira a sua profissao: ")

usuario = Usuario(nome, cidade, profissao)

print(usuario)