#  Dado um ano ano, verifique se é bissexto (divisível por 4, mas não por 100, a menos que seja divisível por 400)  

ano = 2024
bissexto = (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0)
print("Exercício 10:", bissexto)