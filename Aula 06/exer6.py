# Peça 04 números notas e calcule a média ponderada com Peso 1, 2,3 e 4 respectivamente

n1 = float(input('Digite a primeira nota:'))
n2 = float(input('Digite a segunda nota:'))
n3 = float(input('Digite a terceira nota:'))
n4 = float(input('Digite a quarta nota:'))

mp=(n1*1+n2*2+n3*3+n4*4)/10

print(f'Sua média ponderada é {mp:.2f}se for maior que 6, parábens')