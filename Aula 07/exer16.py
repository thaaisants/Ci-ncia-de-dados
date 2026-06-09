# Categoria de Natação: Peça a idade e classifique em categoria de natação

idade = int(input("Digite a idade: "))

if idade <= 7:
    print("Categoria: Infantil A")
elif idade <= 10:
    print("Categoria: Infantil B")
elif idade <= 13:
    print("Categoria: Juvenil A")
elif idade <= 17:
    print("Categoria: Juvenil B")
else:
    print("Categoria: Adulto")