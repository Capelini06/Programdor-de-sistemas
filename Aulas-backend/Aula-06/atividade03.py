def media(nota1, nota2, nota3, nota4):
    return (nota1 + nota2 + nota3 + nota4)/ 4



nota1 = float(input("Insira a primeira nota: "))
nota2 = float(input("Insira a segunda nota: "))
nota3 = float(input("Insira a terceira nota: "))
nota4 = float(input("Insira a quarta nota: "))


mediaNotas = media(nota1, nota2, nota3, nota4)
aprovado = mediaNotas > 7

print(f"Média: {mediaNotas:.2f}")
print(f"Aprovado: {aprovado}")