idade = int(input("Digite a sua idade: "))
possuiIngresso = True

if(idade >= 18 and possuiIngresso):
    print("Entrada autorizada!")
else:
    print("Entrada negada!")

print("==================================")

possuiCartao = True
possuiDinheiro = True



if(possuiCartao or possuiDinheiro):
    print("A compra pode ser efetuada!")
else:
    print("A compra não pode ser efetuada!")