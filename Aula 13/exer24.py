# 24. Banco com WHILE - Sistema bancário simples com saldo 

saldo = 1000

while True:
    print("\n1 - Consultar saldo")
    print("2 - Depositar")
    print("3 - Sacar")
    print("0 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        print("Saldo:", saldo)

    elif opcao == "2":
        valor = float(input("Valor: "))
        saldo += valor

    elif opcao == "3":
        valor = float(input("Valor: "))

        if valor <= saldo:
            saldo -= valor
        else:
            print("Saldo insuficiente!")

    elif opcao == "0":
        break