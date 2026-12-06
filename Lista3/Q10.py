latencias = []

print("Digite as 10 medições de latência (em ms):")

for i in range(10):
    valor = float(input(f"Medição {i + 1}: "))
    latencias.append(valor)

menor_latencia = min(latencias)
print(f"\nA menor latência registrada foi: {menor_latencia} ms")
