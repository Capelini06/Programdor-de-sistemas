nota = float(input("Insira a nota: "))
faltas = int(input("Insira as faltas: "))

situacao = nota >= 7 and faltas <= 12

print(f"Aprovado: {situacao}")