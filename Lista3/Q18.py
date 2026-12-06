equipamentos = []

# 1. Cadastro dos 5 equipamentos
for i in range(5):
    print(f"--- Cadastro do {i + 1}º equipamento ---")
    nome = input("Nome do equipamento: ")
    preco = float(input("Preço do equipamento (R$): "))
                    
    equipamentos.append({"nome": nome, "preco": preco})


print("\n=== Equipamentos Cadastrados ===")
for item in equipamentos:
    print(f"Equipamento: {item['nome']} | Preço: R$ {item['preco']:.2f}")

mais_caro = equipamentos[0]  

for item in equipamentos:
    if item["preco"] > mais_caro["preco"]:
        mais_caro = item

print("\n=== Equipamento Mais Caro ===")
print(f"Nome: {mais_caro['nome']} | Preço: R$ {mais_caro['preco']:.2f}")
