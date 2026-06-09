# Conversor de Temperatura: Peça temperatura em Fahrenheit e converta para kelvin 

fahrenheit = float(input("Digite a temperatura em Fahrenheit: "))

kelvin = (fahrenheit - 32) * 5/9 + 273.15

print(f"Temperatura em Kelvin: {kelvin:.2f} K")
