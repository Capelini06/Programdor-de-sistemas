class Candidato:
    _candidatos = []
    def __init__(self, nome, idade, escolaridade):
        self.nome = nome
        self.idade = idade
        self.escolaridade = escolaridade
        Candidato._candidatos.append(self)

    def processoSeletivo(self):
        if(self.idade >= 18):
            return f"Situação: Aprovado"
        else:
            return f"Situação: Reprovado"

    @classmethod
    def listarTodos(cls):
        return list(cls._candidatos)

    def __str__(self):
        return f"Nome: {self.nome}  |   Escolaridade: {self.escolaridade}   |   {self.processoSeletivo()}\n"

qta = int(input("Insira quantos candidatos voce quer inserir: "))

for i in range(qta):
    nome = input("Insira o nome: ")
    idade = int(input("Insira a idade: "))
    escolaridade = input("Insira a escolaridade: ")
    candidato = Candidato(nome, idade, escolaridade)

for candidato in Candidato.listarTodos():
    print(candidato)