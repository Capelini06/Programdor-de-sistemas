class Aluno:
    notas = []
    def __init__(self,nota):
        self.nota = nota
        self.notas.append(nota)

    def adicionarNota(self, nota):
        self.notas.append(nota)

    @classmethod
    def calcularMedia(self):
        return sum(self.notas)/ len(self.notas)
    
    def __str__(self):
        texto = ""
        for i, nota in enumerate(self.notas, start=1):
            texto += f"Nota {i}: {nota}\n"
        texto += f"Media: {self.calcularMedia():.2f}"
        return texto

for i in range(1, 4):
    dar_nota = Aluno(float(input("diga a nota do aluno: ")))


media = Aluno.calcularMedia()

aluno01 = Aluno(media)

print(aluno01)