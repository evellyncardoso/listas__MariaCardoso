maior_uso = None

for periodo in range(1, 16):
    uso = float(input(f"Digite a utilização do processador no {periodo}º período (%): "))
        
    if maior_uso is None or uso > maior_uso:
        maior_uso = uso

print(f"\nO maior valor de utilização observado foi: {maior_uso}%")
