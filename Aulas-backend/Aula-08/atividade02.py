def aprovacao(nota):
    if(nota >= 6):
        print("Aprovado!")
    else:
        print("Reprovado!")

nota = float(input("Insira a nota do aluno: "))

aprovacao(nota)