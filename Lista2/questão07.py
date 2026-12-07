notas = []
quantidade = int(input("Digite a quantidade de notas: "))
for i in range(quantidade):
    nota = float(input("Digite a nota: "))
    notas.append(nota)
try:
    media = sum(notas) / len(notas)
    print("A média das notas é:", media)
except ZeroDivisionError:
    print("Não é possível calcular a média de uma lista vazia.")