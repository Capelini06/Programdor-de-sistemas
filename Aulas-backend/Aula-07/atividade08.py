class Divisao:
    def __init__(self, num1, num2):
        self.num1 = num1;
        self.num2 = num2;

    def divInteiro(self):
        return self.num1 / self.num2

    def divResto(self):
        return self.num1%self.num2

    def __str__(self):
        return f"Divisão inteiro: {self.divInteiro():.0f}   |   Divisão resto: {self.divResto()}"

num1 = int(input("Insira um numero: "))
num2 = int(input("Insira um numero: "))

div = Divisao(num1, num2)

print(div)