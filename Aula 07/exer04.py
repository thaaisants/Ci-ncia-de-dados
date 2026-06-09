# Desconto em Produto: Peça o preço de um produto e aplique 20% de desconto 

preco = float(input("Digite o preço do produto: R$ "))

desconto = preco * 0.20
preco_final = preco - desconto

print(f"Preço com desconto: R$ {preco_final:.2f}")