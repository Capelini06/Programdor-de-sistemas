class Filme:
    def __init__(self, titulo, ano, nota, duracao):
        self.titulo = titulo
        self.ano = ano
        self.nota = nota
        self.duracao = duracao
    def __str__(self):
        return(f"Titulo: {self.titulo}\nAno: {self.ano}\nNota: {self.nota}/5\nDuração: {self.duracao} minutos")

titulo = input("Insira o titulo do filme: ")
ano = input("Insira o ano do filme: ")
nota = float(input("Insira a nota do filme: "))
duracao = int(input("Insira a duracao do filme em minutos: "))

filme01 = Filme(titulo, ano, nota, duracao)

print("===============================================")

print(filme01)