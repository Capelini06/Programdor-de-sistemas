class Circulo:
    def __init__(self, raio):
        self.raio = raio

    def area(self):
        return 3.1415 * (self.raio**2)

    def __str__(self):
        return f"Area: {self.area():.2f}"

raio = float(input("Raio: "))

circ = Circulo(raio)

print(circ)