codigo1 = int(input("Digite o primeiro código inteiro: "))
codigo2 = int(input("Digite o segundo código inteiro: "))

inicio = min(codigo1, codigo2)
fim = max(codigo1, codigo2)

print(f"\nIdentificadores no intervalo entre {inicio} e {fim}:")

for identificador in range(inicio, fim + 1):
    print(identificador)
