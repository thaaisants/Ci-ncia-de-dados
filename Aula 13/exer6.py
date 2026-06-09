# 6. Fibonacci - Gerar sequência de Fibonacci usando WHILE

a = 0
b = 1
contador = 0

while contador < 10:
    print(a)
    proximo = a + b
    a = b
    b = proximo
    contador += 1