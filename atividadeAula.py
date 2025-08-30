print("CALCULADORA CONSUMO DE COMBUSTÍVEL") 

km = float(input("INSIRA A QUANTIDADE DE QUILOMETROS PERCORRIDOS: "))
litros = float(input("INSIRA A QUANTIDADE DE LITROS DE GASOLINA GASTOS: "))

consumoGasolina = km / litros

consumoEtanol = consumoGasolina * 0.7

print("Consumo em Gasolina: " + str(consumoGasolina) + "Km/L")
print("Consumo em Etanol: " + str(consumoEtanol) + "Km/L")