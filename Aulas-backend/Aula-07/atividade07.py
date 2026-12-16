class Triangulo:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        return (self.base * self.altura) / 2

    def __str__(self):
        return f"Area: {self.area()}"

base = float(input("Insira a base: "))
altura = float(input("Insira a altura: "))

tri = Triangulo(base, altura)

print(tri)