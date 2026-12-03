valor_emprestado=float(input("digite o valor do emprestimo (R$):").replace(",","."))
juros_taxa_mensal=float(input("digite a taxa de juros mensal(%):").replace(",","."))
quantidade_meses=int(input("digite a quantidade de meses:"))
taxa_decimal=juros_taxa_mensal/100
juros_pagos=valor_emprestado*taxa_decimal*quantidade_meses
montante_total=valor_emprestado=juros_pagos
print("\n"+"="*35)
print(f"RESUMO DO FINANCIAMENTO")
print("="*35)
print(F"juros pagos ao final: R$ {juros_pagos:.2f} ")
print(f"Montante total a pagar: R$ {montante_total:.2f}")
print("="*35)