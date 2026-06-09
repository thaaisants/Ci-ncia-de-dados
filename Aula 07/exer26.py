# Senha Forte: Peça uma senha. Verifique se tem pelo menos 8 caracteres E contém pelo menos um número E pelo menos uma letra maiúscula. 

senha = input("Digite uma senha: ")

tem_numero = any(caractere.isdigit() for caractere in senha)
tem_maiuscula = any(caractere.isupper() for caractere in senha)

if len(senha) >= 8 and tem_numero and tem_maiuscula:
    print("Senha forte.")
else:
    print("Senha fraca.")