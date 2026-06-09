# Classificação de Produto: Peça o preço e a categoria de um produto (A, B ou C). O produto é considerado premium se (categoria for 'A' E preço > 100) OU (categoria for 'B' E preço > 200). 

preco = float(input('Digite o preço do produto:'))
categoria = input('Digite a categotia(A,B ou C:')

if (categoria == 'A' and preco > 100) or (categoria == 'B' and preco > 200):
    print("Produto premium.")
else:
    print("Produto comum.")
