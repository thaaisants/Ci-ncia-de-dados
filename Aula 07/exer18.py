# Verificação de Idade e Renda: Peça idade e renda mensal. A pessoa pode receber um empréstimo se tiver mais de 21 anos E renda superior a R$ 2000.

idade = int(input('Qual a sua idade?:'))

renda = float(input('Qual a sua renda mensal?:'))

if idade > 21 and renda > 2000.00:
    print('Parabéns, você pode pegar um empréstimo conosco')

else:
    print('Infelizmente, não podemos fazer um empréstimo para você')