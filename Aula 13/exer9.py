# 9. Calculadora Simples - Calculadora com menu interativo usando WHILE

while True:
    print("\n1 - Somar")
    print("2 - Subtrair")
    print("3 - Multiplicar")
    print("4 - Dividir")
    print("0 - Sair")

    opcao = int(input("Escolha: "))

    if opcao == 0:
        break

    n1 = float(input("Primeiro número: "))
    n2 = float(input("Segundo número: "))

    if opcao == 1:
        print("Resultado:", n1 + n2)
    elif opcao == 2:
        print("Resultado:", n1 - n2)
    elif opcao == 3:
        print("Resultado:", n1 * n2)
    elif opcao == 4:
        print("Resultado:", n1 / n2)