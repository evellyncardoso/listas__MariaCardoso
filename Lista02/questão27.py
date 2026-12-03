texto = input("Digite um texto: ")

texto = texto.lower()

letras = []

for caractere in texto:
    if caractere.isalpha() and caractere not in letras:
        letras.append(caractere)

for letra in letras:
    quantidade = 0

    for caractere in texto:
        if caractere == letra:
            quantidade += 1

    print(letra, ":", quantidade)