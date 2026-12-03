soma = 0
quantidade = 0
while quantidade < 10:
    numero = int(input("Digite um número divisível por 6: "))
    if numero % 6 == 0:
        soma += numero
        quantidade += 1
    else:
        print("Número inválido. Por favor, digite um número divisível por 6.")
print("A soma dos números divisíveis por 6 é:", soma)