def calcular_resultado(valor1: int, valor2: int) -> int:
    produto = valor1 * valor2
            
    if produto <= 1000:
        return produto
    else:
        return valor1 + valor2

print(calcular_resultado(20, 30)) 
print(calcular_resultado(40, 30))