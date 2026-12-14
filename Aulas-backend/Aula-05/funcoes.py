#Funções

def saudacao(nome):
    print(f"Ola {nome}, seja bem-vindo ao sistema.")

def maiorDeIdade(idade):
    if(idade >= 18):
        print("Você é maior de idade.")
    else:
        print("Você é menor de idade")

def separacao():
    print("============================================")


nomes = ["Guilherme", "Allan", "Bruna"]
idades=[20, 29, 15]

saudacao(nomes[0])
maiorDeIdade(0)

separacao()

saudacao(nomes[1])
maiorDeIdade(0)

separacao()

saudacao(nomes[2])
maiorDeIdade(0)