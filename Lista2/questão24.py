convidados = [
    "Ana",
    "Maria",
    "João",
    "Pedro",
    "Carlos"
]

# Convite inicial
for pessoa in convidados:
    print("Olá,", pessoa + "! Você está convidado para o jantar.")

# Um convidado não poderá comparecer
convidados[2] = "Lucas"

print("\nLista atualizada de convidados:")

for pessoa in convidados:
    print("Olá,", pessoa + "! Você está convidado para o jantar.")

# Adicionando três novos convidados
convidados.insert(0, "Julia")
convidados.insert(len(convidados) // 2, "Gabriel")
convidados.append("Marcos")

print("\nNovos convidados:")

for pessoa in convidados:
    print("Olá,", pessoa + "! Você está convidado para o jantar.")

# A mesa não chegará a tempo
print("\nInfelizmente, a mesa maior não chegará a tempo.")

while len(convidados) > 2:
    removido = convidados.pop()
    print(removido, "não poderá participar do jantar.")

# Confirmando os dois convidados restantes
print("\nOs dois convidados restantes são:")

for pessoa in convidados:
    print("Olá,", pessoa + "! Seu convite está confirmado.")

# Removendo os dois nomes
convidados.clear()

print("\nLista final:", convidados)