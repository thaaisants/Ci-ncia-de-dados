# Validação de Email: Peça um email. Verifique se contém "@" E ".", mas NÃO contém espaços em branco. 

email = input("Digite um email: ")

if "@" in email and "." in email and not (" " in email):
    print("Email válido.")
else:
    print("Email inválido.")