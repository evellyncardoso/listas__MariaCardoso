agenda = {"João": "123456789", "Maria": "987654321", "Pedro": "555555555", "Ana": "111111111"}
nome = input("Digite o nome da pessoa que deseja consultar o número de telefone: ")
if nome in agenda:
    print("O número de telefone de", nome, "é:", agenda[nome])
else:
    print("Nome não encontrado na agenda.")