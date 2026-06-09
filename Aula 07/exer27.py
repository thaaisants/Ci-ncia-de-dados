# Desconto Especial: Peça a idade e se é estudante (S/N). Ofereça desconto especial se (idade < 18 OU idade > 65) E for estudante. 

idade = int(input("Digite sua idade: "))
estudante = input("É estudante? (S/N): ")

if (idade < 18 or idade > 65) and estudante == 'S':
    print("Tem direito ao desconto especial.")
else:
    print("Não tem direito ao desconto.")
