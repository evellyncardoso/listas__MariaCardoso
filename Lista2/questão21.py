programacao = float(input("horas de estudo de programação: "))
banco_de_dados = float(input("horas de estudo de banco de dados: "))
redes = float(input("horas de estudo de redes: "))
if programacao < 0 or banco_de_dados < 0 or redes < 0:
    print("Erro: as horas de estudo não podem ser negativas.")
else:
    total_horas = programacao + banco_de_dados + redes
    print("Carga horária total planejada:", total_horas, "horas.")