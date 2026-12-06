print("=== BEM-VINDO AO GERADOR DE TABUADA ===\n")

while True:
  try:
    numero = int(input("Digite um número inteiro entre 1 e 10: "))
    if 1 <= numero <= 10:
      break
    else:
      print("Ops! Por favor, escolha apenas números de 1 a 10.\n")
  except ValueError:
   print("Entrada inválida! Digite apenas números inteiros.\n")

print(f"\n--- TABUADA DO {numero} ---")
for i in range(1, 11):
  resultado = numero * i

print(f"  {numero} x {i:2d} = {resultado}")
print("-----------------------")
                                                                            