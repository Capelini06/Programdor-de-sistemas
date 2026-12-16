class Aluno:
    def __init__(self, nota1, nota2, nota3, peso1, peso2, peso3):
        self.nota1 = nota1
        self.nota2 = nota2
        self.nota3 = nota3
        self.peso1 = peso1
        self.peso2 = peso2
        self.peso3 = peso3

    def media(self):
        return ((self.nota1 * self.peso1) + (self.nota2 * self.peso2) + (self.nota3 * self.peso3)) /  (self.peso1 + self.peso2 + self.peso3)

    def __str__(self):
        return f"Media: {self.media()}"

nota1 = float(input("nota1: "))
nota2 = float(input("nota2: "))
nota3 = float(input("nota3: "))
peso1 = float(input("peso1: "))
peso2 = float(input("peso2: "))
peso3 = float(input("peso3: "))

aluno = Aluno(nota1, nota2, nota3, peso1, peso2, peso3)

print(aluno)