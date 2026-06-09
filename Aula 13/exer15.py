# 16. Soma Dígitos com FOR - Somar dígitos individuais de um número 

numero = input("Digite um número: ")

soma = 0

for digito in numero:
    soma += int(digito)

print("Soma dos dígitos:", soma)