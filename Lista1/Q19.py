def calcular_corrente():
    print("---Calculadora de corrente eletrica---")
    try:
       potencia=float(input("digite a potencia do aparelho (em Watts):")) 
       tensao=float(input("digite a tensao de funcionamento (em volts):"))
       
       if tensao==0:
           print("Erro: A tensao não pode ser zero.")
           return
       corrente=potencia/tensao
       print(f"\n A corrente eletrica aproximada é de: {corrente:.2f} Amperes (A)")
    except ValueError:
        print("Erro: Por favor, insira apenas valores númericos válidos.") 
if __name__=="__main__":
    calcular_corrente()