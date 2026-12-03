idade=int(input("Digite a idade da pessoa:"))
if idade <0:
    print("Idade invalida")
elif idade<= 12:
    print("criança")
elif idade<=18:
    print("adolescente")
else:
    print("Adulto")