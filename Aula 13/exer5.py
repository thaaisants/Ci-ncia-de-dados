# 5. Adivinhação - Jogo de adivinhar número com dicas usando WHILE

numero_secreto = 7
palpite = 0

while palpite != numero_secreto:
    palpite = int(input("Adivinhe o número: "))

    if palpite < numero_secreto:
        print("Muito baixo!")
    elif palpite > numero_secreto:
        print("Muito alto!")

print("Parabéns! Você acertou.")