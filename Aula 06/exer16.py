# Classifique uma idade: criança (0-12), adolescente (13-17), adulto (18-59), idoso (60+)

idade = int(input('Digite sua idade:'))

if 0 <= idade <= 12:
    print("Criança")
elif 13 <= idade <= 17:
    print("Adolescente")
elif 18 <= idade <= 59:
    print("Adulto")
elif idade >= 60:
    print("Idoso")
else:
    print("Idade inválida")