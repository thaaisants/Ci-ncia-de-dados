# 20. Jogo da Forca Simplificado - Jogo da forca com palavras 

palavra = "python"
tentativas = 6
acertos = ""

while tentativas > 0:
    letra = input("Digite uma letra: ")

    if letra in palavra:
        acertos += letra

    exibicao = ""

    for l in palavra:
        if l in acertos:
            exibicao += l
        else:
            exibicao += "_"

    print(exibicao)

    if exibicao == palavra:
        print("Você venceu!")
        break

    tentativas -= 1