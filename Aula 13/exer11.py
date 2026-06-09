# 12. Média com WHILE - Calcular média de números até digitar 0

soma = 0
quantidade = 0

while True:
    numero = float(input("Digite um número (0 encerra): "))

    if numero == 0:
        break

    soma += numero
    quantidade += 1

if quantidade > 0:
    print("Média:", soma / quantidade)