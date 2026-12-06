codigos = []

for i in range(10):
    codigo = int(input(f"Digite o {i + 1}º código de evento: "))
    codigos.append(codigo)

contagem = {}
for codigo in codigos:
    if codigo in contagem:
        contagem[codigo] += 1
    else:
        contagem[codigo] = 1

print("\n--- Frequência dos Códigos ---")
for codigo, quantidade in contagem.items():
    print(f"Código {codigo}: {quantidade} ocorrência(s)")
