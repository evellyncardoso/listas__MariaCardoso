
matriz = []
tem_repetido = False
valores_vistos = set()

print("Digite os valores reais para a matriz 4x3:")

for i in range(4):
    linha = []
    for j in range(3):
        valor = float(input(f"Elemento [{i}][{j}]: "))
        linha.append(valor)
                                
        if valor in valores_vistos:
            tem_repetido = True
        else:
            valores_vistos.add(valor)
                                                                                            
    matriz.append(linha)

print("\nResultado da análise:")
if tem_repetido:
    print("Existem valores repetidos na matriz.")
else:
    print("Não existem valores repetidos na matriz. Todos os dados são únicos.")
