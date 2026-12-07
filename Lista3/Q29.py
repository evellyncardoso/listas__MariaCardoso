import csv

estudantes = []
aprovados = 0
reprovados = 0
total_estudantes = 10

print("--- CADASTRO DE NOTAS DA TURMA ---")

for i in range(total_estudantes):
    print(f"\nEstudante {i + 1}:")
    nome = input("Nome: ")
    nota1 = float(input("Primeira nota: "))
    nota2 = float(input("Segunda nota: "))

    media = (nota1 + nota2) / 2

    if media >= 6.0:
        situacao = "APROVADO"
        aprovados += 1
    else:
        situacao = "REPROVADO"
        reprovados += 1

    estudantes.append([nome, nota1, nota2, media, situacao])

print("\n" + "=" * 65)
print("RELATÓRIO DE DESEMPENHO ACADÊMICO")
print("=" * 65)
print(f"{'NOME':<20} {'NOTA 1':<8} {'NOTA 2':<8} {'MÉDIA':<8} {'SITUAÇÃO'}")
print("-" * 65)

for est in estudantes:
    nome, n1, n2, med, sit = est
    print(f"{nome:<20} {n1:<8.1f} {n2:<8.1f} {med:<8.1f} {sit}")

print("-" * 65)
print(f"Total de Aprovados: {aprovados}")
print(f"Total de Reprovados: {reprovados}")
print("=" * 65)

with open("notas.csv", mode="w", newline="", encoding="utf-8") as arquivo:
    # O delimitador ';' facilita a abertura direta no Excel em português
    escritor = csv.writer(arquivo, delimiter=";")
        
    escritor.writerow(["Nome", "Nota 1", "Nota 2", "Media", "Situacao"])
        
    for est in estudantes:
        escritor.writerow([est[0], f"{est[1]:.1f}", f"{est[2]:.1f}", f"{est[3]:.1f}", est[4]])

print("\nDados salvos com sucesso no arquivo 'notas.csv'!")
