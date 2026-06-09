# 18. Validador de Email - Validar email contendo "@" e "."
 
email = input("Digite o e-mail: ")

if "@" in email and "." in email:
    print("E-mail válido")
else:
    print("E-mail inválido")