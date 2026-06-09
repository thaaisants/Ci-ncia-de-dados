# Peça a soma de dois números inteiros e mostre o resto da divisão do resultado da soma pelo segundo.

num1 = int(input("Digite o primeiro número inteiro: "))
num2 = int(input("Digite o segundo número inteiro: "))

soma = num1 + num2
resto = soma % num2

print("A soma é:", soma)
print("O resto da divisão da soma pelo segundo número é:", resto)