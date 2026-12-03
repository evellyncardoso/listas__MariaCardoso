tensao=float(input("digite a tensao de funcionamento(em volts):"))
corrente=float(input("digite a corrente eletrica consumida (em amperes):"))

potencia=tensao*corrente

print(f"A potencia elétrica do equipamento é: {potencia:.2f}W")