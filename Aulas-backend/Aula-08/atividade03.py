def desconto(valor):
    if valor >= 200:
        valor = valor - (valor*(10/100))
        print(f"Valor: {valor:.2f}")
    else:
        print(f"Valor: {valor:.2f}")

valor = float(input("Insira o valor da compra: "))

desconto(valor)