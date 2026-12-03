medicoes =[]
for i in range(5):
    valor = float(input(f"Digite a medicao {i+1}:")) 
    medicoes.append(valor)
medicoes_validas=[m for m in medicoes if 0 <m<1000]
if len(medicoes_validas)>0:
    media=sum(medicoes_validas)/len(medicoes_validas)
    print(f"media da medicoes validas: {media:.2f}")
else:
    print("Nenhuma das cinco medicoes é valida.")