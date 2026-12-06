contador = 0
soma = 0

print("Digite 10 códigos numéricos divisíveis por 3:")

while contador < 10:
    try:
        codigo = int(input(f"Informe o {contador + 1}º código válido: "))
                    
        if codigo % 3 == 0:
           soma += codigo
           contador += 1
        else:
           print("Código inválido! O número precisa ser divisível por 3. Tente novamente.")
                                                                                            
    except ValueError:
        print("Entrada inválida! Por favor, digite apenas números inteiros.")

print("-" * 40)
print(f"A soma dos 10 códigos válidos é: {soma}")
