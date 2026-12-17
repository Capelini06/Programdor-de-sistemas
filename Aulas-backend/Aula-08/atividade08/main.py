from entrega import Entrega
from pedido import Pedido

nome = input("Insira o seu nome: ")
valor = float(input("Insira o valor da compra: "))
distancia = float(input("Insira a distancia: "))

pedido = Pedido(nome, valor, distancia)
entrega = Entrega()

print(entrega.resumo(pedido))