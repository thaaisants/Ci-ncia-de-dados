# 2. Tabuada Interativa - Gerar tabuada de um número usando FOR

numero = int(input("Digite um número: "))

for i in range(1, 11):
    print(f"{numero} x {i} = {numero * i}")