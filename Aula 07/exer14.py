# Triângulo Válido: Peça três lados e verifique se podem formar um triângulo 

lado1 = float(input("Digite o primeiro lado: "))
lado2 = float(input("Digite o segundo lado: "))
lado3 = float(input("Digite o terceiro lado: "))

if (lado1 + lado2 > lado3) and (lado1 + lado3 > lado2) and (lado2 + lado3 > lado1):
    print("Os lados podem formar um triângulo.")
else:
    print("Os lados NÃO podem formar um triângulo.")