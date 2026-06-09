# 23. Palíndromo com FOR - Verificar se palavra é palíndromo 

palavra = input("Digite uma palavra: ").lower()

invertida = ""

for letra in palavra:
    invertida = letra + invertida

if palavra == invertida:
    print("É palíndromo")
else:
    print("Não é palíndromo")