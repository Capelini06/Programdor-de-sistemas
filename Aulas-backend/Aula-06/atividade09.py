def calculoDesconto(preco, desconto):
    return preco - (preco*(desconto/100))

preco = float(input("Insira o preço: "))
desconto = int(input("Insira o desconto em porcentagem: "))

print(f"Valor final: {calculoDesconto(preco, desconto)}")