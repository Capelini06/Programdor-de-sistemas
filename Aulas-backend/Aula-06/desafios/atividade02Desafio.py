class Aluno:
    _alunos = []
    def __init__(self, nome, notas=None):
        self.nome = nome
        self.notas = list(notas) if notas else []
        Aluno._alunos.append(self)

    def darNota(self, nota):
        self.notas.append(nota)

    def calcularMedia(self):
        if not self.notas:
            return 0.0
        return sum(self.notas)/ len(self.notas)

    def calcularFalta(self):
        return 7 - self.calcularMedia()

    def __str__(self):
        texto = "";
        texto += f"{self.nome}  |   Media: {self.calcularMedia():.2f}   |   "
        if(self.calcularFalta() > 0):
            texto += f"Situação: Reprovado  |   Falta {self.calcularFalta():.2f} pontos para passar"
        else:
            texto += "Situação: Aprovado"
        return texto

    @classmethod
    def listarTodos(cls):
        return list(cls._alunos)

qtaAlunos = int(input("Quantos alunos voce quer colocar as notas: "))

for i in range(qtaAlunos):
    nome = input("Nome do aluno: ")
    aluno = Aluno(nome)
    for j in range(4):
        aluno.darNota(float(input(f"Nota {j + 1} de {nome}: ")))

for aluno in Aluno.listarTodos():
    print(aluno)