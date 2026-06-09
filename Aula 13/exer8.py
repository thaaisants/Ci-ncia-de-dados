# 8. Verificador de Primo - Verificar se número é primo usando FOR

numero = int(input("Digite um número: "))

primo = True

for i in range(2, numero):
    if numero % i == 0:
        primo = False
        break

if primo and numero > 1:
    print("É primo")
else:
    print("Não é primo")