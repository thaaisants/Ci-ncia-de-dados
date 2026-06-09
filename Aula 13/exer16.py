# 17. Progressão Aritmética - Gerar PA com termo inicial e razão

inicio = int(input("Primeiro termo: "))
razao = int(input("Razão: "))

for i in range(10):
    print(inicio + (i * razao))