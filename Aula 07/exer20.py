# Dia Útil: Peça um dia da semana (1-7). Verifique se é um dia útil (2ª a 6ª feira) E não é feriado (considere um feriado fixo, como 25/12).

dia_semana = int(input("Digite o dia da semana (1-7): "))

dia = int(input("Digite o dia do mês: "))
mes = int(input("Digite o mês: "))


dia_util = dia_semana >= 2 and dia_semana <= 6
feriado = (dia == 25 and mes == 12)

if dia_util and not feriado:
    print("É um dia útil e não é feriado.")
else:
    print("Não é um dia útil ou é feriado.")