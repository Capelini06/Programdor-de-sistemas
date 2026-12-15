def nomeCompleto(nome, sobrenome):
    return nome + " " + sobrenome

nome = input("Insira o seu nome: ")
sobrenome = input("Insira o seu sobrenome: ")

print(f"Seu nome completo é: {nomeCompleto(nome, sobrenome)}")