n = int(input("Digite um número inteiro: "))

for i in range(2, n + 1):

    for j in range(i):
        print(i, end="")

    print()
