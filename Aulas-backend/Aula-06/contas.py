

def soma(n1, n2):
    return n1 + n2

def subtracao(n1, n2):
    return n1 - n2

def mult(n1, n2):
    return n1 * n2

def divInteiro(n1, n2):
    return n1 / n2

def divResto(n1, n2):
    return n1%n2

def potencia(n1, n2):
    return n1**n2

n1 = float(input("Escreva um numero: "))
n2 = float(input("Escreva outro numero: "))

print(f"Soma: {n1} + {n2} = {soma(n1, n2)}")
print(f"Subtração: {n1} - {n2} = {subtracao(n1, n2)}")
print(f"Multiplicação: {n1} * {n2} = {mult(n1, n2)}")
print(f"Divisão por inteiro: {n1} / {n2} = {divInteiro(n1, n2):.2f}")
print(f"Resto da divisão: {n1} / {n2} = {divResto(n1, n2)}")
print(f"Potencia: {n1}**{n2} = {potencia(n1, n2)}")

