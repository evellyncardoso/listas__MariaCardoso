horas=float(input("Digite as horas planejadas de estudo:"))
if horas <10:
    print("Quantidade de horas muito baixa.")
elif horas>40:
    print("Quantidade de horas muito alta.")
else:
    print(f"Plano configurado com {horas} horas.")