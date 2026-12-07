alunos = {"João": {"nota01": 8.0, "nota02": 7.5, "nota03": 7.75}, "Maria": {"nota01": 9.0, "nota02": 8.0, "nota03": 8.5}, "Pedro": {"nota01": 6.0, "nota02": 5.5, "nota03": 5.75}, "Ana": {"nota01": 10.0, "nota02": 9.5, "nota03": 9.75}}
for nome, notas in alunos.items():
    print("Aluno:", nome)
    print("Nota 01:", notas["nota01"])
    print("Nota 02:", notas["nota02"])
    print("Nota 03:", notas["nota03"])
    media = (notas["nota01"] + notas["nota02"] + notas["nota03"]) / 3
    if media >= 7.0:
        print("Situação: Aprovado")
    else:
        print("Situação: Reprovado")
    print()
