# Strings
nome1 = "Guilherme"
nome2 = str("Carlos")

# Ints
idade1 = 20
idade2 = int(15)

# Float
nota1 = 8.5
nota2 = float(5.7)

# Boolean
maiorDeIdade1 = True
maiorDeIdade2 = False

# Arrays
compras = ["Arroz", "Banana", "Caju"]
notas = [10, 5.5, 8.95, 7.3]

# Tupla
valoresFixos = ("Guilherme", 20,)
idadesFixas = (10, 18, 22, 49)

# Dicionario
fichaUsuario = {
    "nome": "Guilherme",
    "idade": 20,
    "email": "Guilherme.capelini06@gmail.com",
    "ativo": True
}

print(fichaUsuario["nome"])

print("Meu nome é " + nome1 + "e eu tenho", idade1, "anos de idade e a minha nota foi", nota1, ".")

print("=======================================================")

print(f"Meu nome é {nome2} e eu tenho {idade2} anos de idade e a minha nota foi {nota2}.")

print("=======================================================")

print("O + concatena strings, não pode ser usado com variaveis do tipo inteiro.")

print("O print(f'') permite colocar variaveis direto dentro das aspas, porém as variaveis devem ser chamadas dentro de chaves. Ex.:{variavel}")