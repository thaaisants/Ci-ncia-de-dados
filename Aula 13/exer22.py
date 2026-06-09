# 22. Sequência de Collatz - Gerar sequência matemática famosa 

numero = int(input("Digite um número: "))

while numero != 1:
    print(numero)

    if numero % 2 == 0:
        numero = numero // 2
    else:
        numero = 3 * numero + 1

print(1)