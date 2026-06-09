# 19. Contador de Consoantes - Contar consoantes em um texto 

texto = input("Digite um texto: ").lower()

consoantes = 0

for letra in texto:
    if letra.isalpha() and letra not in "aeiou":
        consoantes += 1

print("Consoantes:", consoantes)