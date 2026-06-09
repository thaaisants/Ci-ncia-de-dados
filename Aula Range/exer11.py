# 7. Total da Compra Dada a lista de preços precos = [19.90, 4.50, 29.99, 15.00, 8.25], use o for para somar todos os valores e exibir o total no final. Dica: Crie uma variável total = 0 antes do loop e vá somando cada item dentro do for

preco = [19.90, 4.50,29.99, 15.00, 8.25]

total = 0 

for preco in preco:
    total += preco 

print("total da compra", total)