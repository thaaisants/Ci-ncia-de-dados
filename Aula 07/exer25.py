# Acesso a Conteúdo: Peça a idade e se é assinante (S/N). O acesso é permitido se (idade >= 18) OU (é assinante E idade >= 16). 

idade = int(input("Digite sua idade: "))
assinante = input("É assinante? (S/N): ")

if idade >= 18 or (assinante == 'S' and idade >= 16):
    print("Acesso permitido.")
else:
    print("Acesso negado.")
