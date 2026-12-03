alunos = {"João": 8.5, "Maria": 9.0, "Pedro": 7.5, "Ana": 9.5}
for nome, nota in alunos.items():
    if nota >= 7.0:
        situação = "Aprovado"
    else:
        situação = "Reprovado"
    print("Aluno:", nome)
    print("Nota:", nota)
    print("Situação:", situação)
    print()    