anterior = 0

print("Ciclo Atual | Ciclo Anterior | Soma")
print("-" * 35)

for atual in range(10):
  soma = atual + anterior
  print(f"{atual:^11} | {anterior:^14} | {soma:^4}")
  anterior = atual