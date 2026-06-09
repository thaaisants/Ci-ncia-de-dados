# 25. Contador Inteligente - Somatória com tratamento de erros 

soma = 0

while True:
    entrada = input("Digite um número (fim para encerrar): ")

    if entrada.lower() == "fim":
        break

    try:
        numero = float(entrada)
        soma += numero
    except ValueError:
        print("Valor inválido!")

print("Soma total:", soma)