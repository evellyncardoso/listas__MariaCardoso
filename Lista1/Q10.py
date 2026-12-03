valor_financiado=float(input("digite o valor finaciado(R$):"))
taxa_mensal=float(input("digite o valor da taxa(%):"))
meses=int(input("digite a quantidade de meses do finaciamento:"))
juros_acumulados=valor_financiado* (taxa_mensal/100)*meses
montante_total=valor_financiado+juros_acumulados
print("\n---Resumo do financiamento---")
print(f"Valor dos Juros acumulados: R$ {juros_acumulados:.2f}")
print(f"Montante total a ser pago: R$ {montante_total:.2f}")