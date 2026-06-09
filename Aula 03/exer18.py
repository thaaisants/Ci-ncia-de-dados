#  Dadas três variáveis booleanas a, b, c, escreva uma expressão que retorne True se pelo menos duas forem verdadeiras  

a = True
b = False
c = True
pelo_menos_duas = (a and b) or (a and c) or (b and c)
print("Exercício 8:", pelo_menos_duas)
