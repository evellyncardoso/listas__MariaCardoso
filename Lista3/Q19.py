cpu_uso = []

for i in range(7):
    valor = int(input(f"Digite o {i + 1}º valor de uso da CPU: "))
    cpu_uso.append(valor)

print("\nValores na ordem inversa:")
for valor in reversed(cpu_uso):
    print(valor)
