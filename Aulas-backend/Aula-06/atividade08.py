def calculoIdade(nascimento, ano):
    return ano - nascimento

nascimento = int(input("Qual seu ano de nascimento: "))
ano = int(input("Qual o ano atual: "))

print(f"Voce tem {calculoIdade(nascimento, ano)} anos de idade")