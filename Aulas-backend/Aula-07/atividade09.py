class Medidas:
    def __init__(self, metro):
        self.metro = metro

    def centimetros(self):
        return self.metro * 100

    def milimetros(self):
        return self.metro * 1000

    def __str__(self):
        return f"Centimetros: {self.centimetros()}  |   Milimetros: {self.milimetros()}"

metro = int(input("Metros: "))

med = Medidas(metro)

print(med)
