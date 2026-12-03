def calcular_comissao(valor_servico):
    """Calcula a comissão de 10% sobre o valor do serviço."""
    
    comissao = valor_servico * 0.10
    
    print("Valor da comissão: R$", comissao)


valor = float(input("Digite o valor do serviço: "))

calcular_comissao(valor)