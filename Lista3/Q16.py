inicio = int(input("Digite o limite inicial do intervalo: "))
fim = int(input("Digite o limite final do intervalo: "))

if inicio > fim:
    inicio, fim = fim, inicio

contador = 0

for codigo in range(inicio, fim + 1):
    if codigo % 7 == 0:
        contador += 1
print(f"Quantidade de códigos múltiplos de 7 no intervalo: {contador}")
