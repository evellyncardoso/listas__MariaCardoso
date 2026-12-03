valor1=float(input("Digite o primeiro valor:"))
valor2=float(input("digite o segundo valor:"))
operacao=input("Escolha a operacao(+,-,*,/):")
if operacao=='+':
    print(f"Resultado: {valor1+valor2}")
elif operacao=='-':
    print(f"Resultado:  {valor1-valor2}")
elif operacao=='*':
    print(f"Resultado:  {valor1*valor2}")
elif operacao=='/':
  if valor2 != 0:
      print(f"Resultado:{valor1/valor2}")
  else:
      print("Erro: Divisao por zero não é permitida.")
else:
    print("Operacao invalida!")