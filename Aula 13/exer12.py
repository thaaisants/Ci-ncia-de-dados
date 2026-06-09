#  13. Tabuada com WHILE - Gerar tabuada usando WHILE em vez de FOR

numero = int(input("Digite um número: "))

contador = 1

while contador <= 10:
    print(f"{numero} x {contador} = {numero * contador}")
    contador += 1