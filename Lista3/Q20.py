medicoes_memoria = []
for i in range(5):
    valor = float(input(f"Digite a memória utilizada no teste {i + 1} (em MB): "))
    medicoes_memoria.append(valor)

soma_total = sum(medicoes_memoria)

print("\nMedições registradas:", medicoes_memoria)
print(f"Soma total da memória utilizada: {soma_total} MB")
