# Classes

class Usuario():                               
    def __init__(self, nome, idade, email):
        self.nome = nome;
        self.idade = idade;
        self.email = email;
    def __str__(self):
        return f"Olá meu nome é {self.nome}! Eu tenho {self.idade} e meu email é {self.email}"


usuario01 = Usuario("Guilherme", 20, "Guilherme.capelini06@gmail.com")
print(usuario01)