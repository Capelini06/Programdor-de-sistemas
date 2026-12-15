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
            texto += f"Situação: Reprovado  |   Falta {self.calcularFalta()} pontos para passar"
        else:
            texto += "Situação: Aprovado"
        return texto

    @classmethod
    def listarTodos(cls):
        return list(cls._alunos)

qtaAlunos = int(input("Quantos alunos voce quer colocar as notas: "))

for i in range(qtaAlunos):
    aluno01 = Aluno()
    nome = input("Nome do aluno: ")
    for i in range(4):
        aluno01.darNota(float(input(f"Adicionar nota: ")))

a1 = Aluno("Ana", [8.5, 9.0, 7.5])
a2 = Aluno("Bruno", [6.0, 7.0, 8.0])
a3 = Aluno("Carla")

for aluno in Aluno.listarTodos():
    print(aluno)