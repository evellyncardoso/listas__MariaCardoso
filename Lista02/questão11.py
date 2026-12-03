estudante = {"nome": "Ana", "matricula": "12345", "idade": 28, "curso": "Tecnico em Informática", "semestre": 2}
for chave, valor in estudante.items():
    print(chave, ":", valor)
print(estudante)
#Atualizar o semestre
estudante["semestre"] = 3
#Adicionar e-mail
estudante["email"] = "anaquellep@gmail.com"
#Remover idade
del estudante["idade"]
#Exibir o dicionário atualizado
for chave, valor in estudante.items():
    print(chave, ":", valor)
print(estudante)