# 21. Multiplicação Russa - Algoritmo de multiplicação russa 

a = int(input("Primeiro número: "))
b = int(input("Segundo número: "))

resultado = 0

while a > 0:
    if a % 2 != 0:
        resultado += b

    a //= 2
    b *= 2

print("Resultado:", resultado)