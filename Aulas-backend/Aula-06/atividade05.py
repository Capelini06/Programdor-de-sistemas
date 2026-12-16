def totalProduto(preco, qta):
    return preco * qta

def totalCompra(produto1, produto2, produto3):
    return produto1 + produto2 + produto3

preco1 = 25.0
preco2 = 6.5
preco3 = 4.0

qta1 = 3
qta2 = 2
qta3 = 4

p1 = totalProduto(preco1, qta1)
p2 = totalProduto(preco2, qta2)
p3 = totalProduto(preco3, qta3)

total = totalCompra(p1, p2, p3)
print(f"Total: {total}")