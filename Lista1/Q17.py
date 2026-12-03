tensao=float(input("digite a tensao fornecida (em volts):"))
resistencia=float(input("digite a resistencia do circuito (ohms):"))

if resistencia != 0:
    corrente=tensao/resistencia
    print(f"A corrente eletrica resultante que circula pelo circuito é: {corrente:.2f}")
else:
    print("Erro: A resistencia não pode ser zero (divisão por zero).")