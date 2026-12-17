class Aluno:
    _alunos = []
    def __init__(self, nome, notas=None):
        self.nome = nome
        self.notas = list(notas) if notas else []
        Aluno._alunos.append(self)

    def darNota(self, nota):
        self.notas.append(nota)

    def media(self):
        if not self.notas:
            return 0.0
        return sum(self.notas)/ len(self.notas)

    def classificacao(self):
        if self.media() >= 9.0:
            return "Excelente"
        elif self.media() >= 7.0:
            return "Aprovado"
        elif self.media() >= 5.0:
            return "Recuperação"
        else:
            return "Reprovado"


    def __str__(self):
        return f"Aluno: {self.nome}   |   Media: {self.media()}   |   Classificação: {self.classificacao()}\n"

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