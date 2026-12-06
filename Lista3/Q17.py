vogais = 0
consoantes = 0
lista_vogais = "aeiou"

for i in range(10):
    letra = input(f"Digite a {i + 1}ª letra: ").strip().lower()

    if len(letra) == 1 and letra.isalpha():
        if letra in lista_vogais:
            vogais += 1
        else:
            consoantes += 1
    else:
        print("Entrada inválida! Digite apenas uma letra.")

print("\n--- Resultado ---")
print(f"Quantidade de vogais: {vogais}")
print(f"Quantidade de consoantes: {consoantes}")
