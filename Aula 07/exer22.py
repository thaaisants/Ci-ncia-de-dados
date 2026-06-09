# Triângulo Retângulo: Peça três lados de um triângulo. Verifique se é um triângulo retângulo (a² = b² + c²) E se todos os lados são diferentes de zero.

a = float(input('Valor do primeiro lado:'))
b = float(input('Valor do segundo lado:'))
c = float(input('Valor do terceiro lado:'))

if a != 0 and b !=0 and c!=0 and (a**2 == b**2 + c**2 or b**2 == a**2 + c**2 or c**2 == a**2 + b**2):
    print('É um triângulo retângulo')

else:
    print('não é')