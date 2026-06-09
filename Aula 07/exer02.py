# Conversor de Moeda: Peça um valor em reais e converta para dólar (use uma cotação fixa)

reais = float(input("Digite o valor em reais: "))

cotacao = 5.20  # cotação fixa do dólar

dolares = reais / cotacao

print(f"Valor em dólar: US$ {dolares:.2f}")