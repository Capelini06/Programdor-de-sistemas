def soma(n1, n2):
    return n1 + n2

def subtracao(n1, n2):
    return n1 - n2

def mult(n1, n2):
    return n1 * n2

def divisao(n1, n2):
    return n1 / n2

n1 = float(input("Insira o primeiro numero: "))
n2 = float(input("Insira o segundo numero: "))

print(f"{n1} + {n2} = {soma(n1, n2)}")
print(f"{n1} - {n2} = {subtracao(n1, n2)}")
print(f"{n1} * {n2} = {mult(n1, n2)}")
print(f"{n1} / {n2} = {divisao(n1, n2)}")