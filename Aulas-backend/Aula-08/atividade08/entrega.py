from pedido import Pedido

class Entrega:
    def calcularEntrega(self, pedido:Pedido):
        if pedido.distancia >= 15:
            return pedido.valor + 25
        elif pedido.distancia >= 5:
            return pedido.valor + 15
        else:
            return pedido.valor + 8

    def resumo(self, pedido:Pedido):
        return f"Frete: {self.calcularEntrega(pedido)}  |   Valor total: R${self.calcularEntrega(pedido)}"