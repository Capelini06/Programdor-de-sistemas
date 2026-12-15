def aumentoSalario(salario, aumento):
    return salario + aumento

def apresentacao(salario, aumento, salarioNovo):
    print("===================================")
    print(f"Salario antigo: {salario}")
    print(f"Aumento: {aumento}")
    print(f"Salario novo: {salarioNovo}")
    print("===================================")

salario = float(input("Informe o seu salario: "))
aumento = float(input("Insira o aumento salarial: "))

salarioNovo = aumentoSalario(salario, aumento)

apresentacao(salario, aumento, salarioNovo)