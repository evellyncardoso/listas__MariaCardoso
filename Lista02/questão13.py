disciplina = {"nome": "Programação", "carga_horaria": 80, "professor": "Mario_Aparecido", "semestre": 2}
chave = input("Digite a chave que deseja consultar (nome, carga_horaria, professor, semestre): ")
if chave in disciplina:
    print("A chave existe no dicionário. O valor correspondente é:", disciplina[chave])
else:
    print("A chave não existe no dicionário.")