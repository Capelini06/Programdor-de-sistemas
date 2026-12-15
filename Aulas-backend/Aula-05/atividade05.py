class Aluno:
    notas = []
    def __init__(self):
        self.notas = []

    def darNota(self, nota):
        self.notas.append(nota)

    def calcularMedia(self):
        return sum(self.notas)/ len(self.notas)

    def __str__(self):
        texto = "";
        for i, nota in enumerate(self.notas, start=1):
            texto += f"Nota {i}: {nota}\n"
        texto += f"\nMedia: {self.calcularMedia():.2f}"
        return texto

aluno01 = Aluno()

for i in range(4):
    aluno01.darNota(float(input(f"Adicionar nota: ")))

print(aluno01)