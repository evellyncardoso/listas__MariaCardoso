notas = []
for i in range(5):
    try:
        nota = float(input("Digite a nota do aluno: "))
        notas.append(nota)
    except ValueError:
        print("Valor inválido. Por favor, digite um número.")
print("As notas digitadas foram:", notas)
for nota in notas:
    print("A nota do aluno é:", nota)
try:
    media = sum(notas) / len(notas)
    print("A média das notas é:", media)
    print("A maior nota é:", max(notas))
    print("A menor nota é:", min(notas))
except ZeroDivisionError:
    print("Nenhuma nota foi cadastrada. Não é possível calcular a média, maior ou menor nota.")                