import json

def cadastrar_equipamentos():
    equipamentos = []
    limite_maximo = 100

    print("=== SISTEMA DE CADASTRO DE EQUIPAMENTOS DE TI ===")

    
    while len(equipamentos) < limite_maximo:
        print(f"\n--- Cadastro do Equipamento {len(equipamentos) + 1}/{limite_maximo} ---")
        
        patrimonio = input("Número do patrimônio: ").strip()
        modelo = input("Modelo do equipamento: ").strip()
        
        while True:
            try:
                ano = int(input("Ano de fabricação: "))
                break
            except ValueError:
                print("Por favor, digite um ano válido (apenas números).")

        situacao = input("Situação atual (ATIVO, MANUTENÇÃO, EMPRÉSTIMO, BAIXADO): ").strip().upper()
        setor = input("Setor onde está instalado: ").strip()

        
        equipamento = {
            "patrimonio": patrimonio,
            "modelo": modelo,
            "ano_fabricacao": ano,
            "situacao": situacao,
            "setor": setor
        }
        equipamentos.append(equipamento)

        
        if len(equipamentos) == limite_maximo:
            print("\nLimite máximo de 100 equipamentos atingido!")
            break

        continuar = input("\nDeseja cadastrar um novo equipamento? (S/N): ").strip().upper()
        if continuar != 'S':
            break

    
    print("\n==========================================")
    print("     TODOS OS EQUIPAMENTOS CADASTRADOS    ")
    print("==========================================")
    for eq in equipamentos:
        print(f"Patrimônio: {eq['patrimonio']} | Modelo: {eq['modelo']} | "
              f"Ano: {eq['ano_fabricacao']} | Situação: {eq['situacao']} | Setor: {eq['setor']}")

    
    print("\n==========================================")
    situacao_busca = input("Digite a situação que deseja pesquisar (ex: ATIVO, MANUTENÇÃO): ").strip().upper()
    
    encontrados = [eq for eq in equipamentos if eq["situacao"] == situacao_busca]

    print(f"\n--- Equipamentos na situação: {situacao_busca} ---")
    if encontrados:
        for eq in encontrados:
            print(f"Patrimônio: {eq['patrimonio']} | Modelo: {eq['modelo']} | "
                  f"Ano: {eq['ano_fabricacao']} | Setor: {eq['setor']}")
    else:
        print("Nenhum equipamento encontrado com essa situação.")

    
    print(f"\nQuantidade de equipamentos encontrados na situação '{situacao_busca}': {len(encontrados)}")

    nome_arquivo = "equipamentos.json"
    with open(nome_arquivo, "w", encoding="utf-8") as arquivo:
        json.dump(equipamentos, arquivo, ensure_ascii=False, indent=4)
    
    print(f"\nDados salvos com sucesso no arquivo '{nome_arquivo}'!")


  if __name__ == "__main__":
    cadastrar_equipamentos()
