def calculoLitros(distancia, consumo):
    return distancia/consumo

def precoLitros(litros, preco):
    return litros * preco

distancia = float(input("Insira a distancia da viagem: ")) 
consumo = float(input("Insira o consumo do veiculo: "))
preco =  float(input("Insira o preço do litro da gasolina: "))

litros = calculoLitros(distancia, consumo)
precoTotal = precoLitros(litros, preco)

print(f"Voce vai gastar R$ {precoTotal:.2f} nessa viagen")