soma = 0
quantidade = 0

for numero in range(1, 21):
    if numero % 2 == 0 and numero > 0 and numero < 20:
        soma += numero
        quantidade += 1

media = soma / quantidade
print(f"A média dos identificadores válidos é: {media}")
