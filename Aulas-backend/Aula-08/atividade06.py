class Conta:
    def __init__(self, nome, saldo):
        self.nome = nome
        self.saldo = saldo

    def depositar(self):
        deposito = float(input("Insira o valor a depositar: "))
        self.saldo += deposito
        print(f"Deposito efetuado. Saldo atual: {self.saldo}")

    def sacar(self):
        saque = float(input("Insira o valor a sacar: "))
        if saque <= 0:
            print (f"O valor do saque deve ser maior que 0")
        elif saque > self.saldo:
            print (f"Saldo insuficiente para realizar o saque. Tente com um valor menor\n")
        else:
            self.saldo -= saque
            print (f"Saque de R${saque} efetuado. Saldo restante: R${self.saldo}")

    def __str__(self):
        return f"Cliente: {self.nome}   |   Saldo: {self.saldo}"

nome = input("Insira o seu nome: ")
saldo = float(input("Insira o seu saldo: "))

conta = Conta(nome, saldo)

bool = True
while(bool):
    print("OPÇÕES:\n1)Depositar\n2)Sacar\n3)Ver informações\n0)Sair")
    opc = int(input("Insira a sua opção: "))
    match opc:
        case 1:
            conta.depositar()
        case 2: 
            conta.sacar()
        case 3:
            print(conta)
        case 0:
            print("Desligando sistema")
            bool = False
        case _:
            print("Opção invalida")