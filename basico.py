'''
# Enquanto: While (Break: quebra a repetição)

lista_aluno = []
while True:
    aluno = input('Digite o nome do aluno:')
    if aluno == "sair":
        break
    lista_aluno.append(aluno.capitalize())
    print(lista_aluno)

# Continue: quebra a repetição no meio e volta p começo

while True:
    num = int(input('Digite um número:'))
    if num == 0:
        break
    if num % 2 == 0:
        continue
    print(num, 'é ímpar')

#iteração - for 

palavra = 'paralelepípedo' 
for letra in palavra:
    if letra == 'd':
        break
    if letra == 'l':
        continue
    print(letra)
'''

#import 
import random

print(random.randint(1,10))