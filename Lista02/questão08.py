nota = []
aprovados = 0
for i in range(10):
    nota_aluno = float(input("Digite a nota do aluno: "))
    nota.append(nota_aluno)
    for nota_aluno in nota:
       if nota_aluno >= 7.0:
        aprovados += 1
print("A quantidade de alunos aprovados é:", aprovados)        