preco_unitario=float(input("digite o preco:"))
quantidade=int(input("digite a quantiade adquirida:"))
desconto=float(input("digite o valor do desconto (em R$):"))
 
valor_total_bruto=preco_unitario*quantidade
valor_final=valor_total_bruto-desconto
print(f"O cliente devera pagar ao final da compra: R${valor_final:.2f}")