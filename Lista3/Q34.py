import csv

equipamentos = []

print("--- Sistema de Cadastro de Manutenção de TI ---")

while True:
    nome = input("\nInforme o nome do equipamento: ").strip()
    
    while True:
        try:
            custo_str = input("Informe o custo estimado do reparo (R$): ").replace(",", ".")
            custo = float(custo_str)
            break
        except ValueError:
            print("Valor inválido! Digite apenas números (ex: 150.50).")
            
    equipamentos.append({"nome": nome, "custo": custo})
    
    continuar = input("Deseja cadastrar outro equipamento? (S/N): ").strip().upper()
    if continuar != "S":
        break

if equipamentos:
    print("\n--- Equipamentos Cadastrados ---")
    for item in equipamentos:
        print(f"- {item['nome']}: R$ {item['custo']:.2f}")
        
    mais_caro = max(equipamentos, key=lambda x: x["custo"])
    print(f"\nEquipamento com maior custo estimado: {mais_caro['nome']} (R$ {mais_caro['custo']:.2f})")
    
    nome_arquivo = "manutencao_ti.csv"
    with open(nome_arquivo, mode="w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo, delimiter=";")
        escritor.writerow(["Equipamento", "Custo Estimado (R$)"]) # Cabeçalho
        
        for item in equipamentos:
            escritor.writerow([item["nome"], f"{item['custo']:.2f}"])
            
    print(f"\nDados salvos com sucesso no arquivo '{nome_arquivo}'!")
else:
    print("\nNenhum equipamento foi cadastrado.")
