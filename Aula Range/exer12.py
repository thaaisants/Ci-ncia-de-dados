# 8. Procurando a Letra 'A' Dada a string 'O Python é uma linguagem fantástica', use o for para contar quantas vezes a letra 'a' (maiúscula ou minúscula) aparece. Dica: Use o método .lower() na string ou verifique as duas condições com if.

frase = 'O Python é uma linguagem fantástica'

contador = 0

for letra in frase.lower():
    if letra == "a":
        contador += 1
