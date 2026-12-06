def calcular_fatorial(n):
    resultado = 1
            
    for i in range(1, n + 1):
        resultado *= i
    return resultado

try:
    numero = int(input("Digite um número inteiro não negativo: "))
                                    
    if numero < 0:
        print("Erro: O fatorial não é definido para números negativos.")
    else:
        fatorial = calcular_fatorial(numero)
        print(f"O fatorial de {numero} ({numero}!) é: {fatorial}")

except ValueError:
    print("Erro: Por favor, insira apenas números inteiros válidos.")
