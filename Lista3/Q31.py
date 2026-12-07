A = {1, 2, 3, 4, 5}
B = {4, 5, 6, 7, 8}

uniao = A | B  # ou A.union(B)
print(f"Todos os elementos (União): {uniao}")

intersecao = A & B  # ou A.intersection(B)
print(f"Presentes nos dois grupos (Interseção): {intersecao}")

apenas_A = A - B  # ou A.difference(B)
print(f"Apenas no Grupo A: {apenas_A}")

apenas_B = B - A  # ou B.difference(A)
print(f"Apenas no Grupo B: {apenas_B}")

exclusivos = A ^ B  # ou A.symmetric_difference(B)
print(f"Apenas em um dos grupos (Diferença Simétrica): {exclusivos}")
