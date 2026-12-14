def saudacao(nome, idade, profissao, cidade):
    print("===============================")
    print(f"Seu nome: {nome}")
    print(f"Sua idade: {idade}")
    print(f"Sua profissão: {profissao}")
    print(f"Sua cidade: {cidade}")
    print("===============================")

nome = input("Insira o seu nome: ")
idade = int(input("Insira a sua idade: "))
profissao = input("Insira a sua profissão: ")
cidade = input("Insira a sua cidade: ")

saudacao(nome, idade, profissao ,cidade)