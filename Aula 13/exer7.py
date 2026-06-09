# 7. Lista de Compras - Criar lista dinâmica com WHILE e exibir com FOR

lista = []

while True:
    item = input("Digite um item (fim para encerrar): ")

    if item.lower() == "fim":
        break

    lista.append(item)

print("\nLista de Compras:")

for item in lista:
    print("-", item)