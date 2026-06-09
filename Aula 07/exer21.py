# Número Especial: Peça um número. Verifique se é divisível por 3 OU por 5, mas NÃO por ambos ao mesmo tempo. 

numero = int(input('Digite um número:'))

if (numero % 3 == 0 or numero % 5 == 0) and not (numero % 3 == 0 or numero % 5 == 0):
    print('núemero especial')

else: 
    print('número não especial')