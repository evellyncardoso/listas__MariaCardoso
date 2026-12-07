def main():
    agenda = []

    print("=== Cadastro de Contatos da Instituição ===")
    while True:
        nome = input("\nNome: ").strip()
        endereco = input("Endereço: ").strip()
        dd = input("DD: ").strip()
        telefone = input("Telefone: ").strip()

        
        contato = {
            "nome": nome,
            "endereco": endereco,
            "dd": dd,
            "telefone": telefone
        }
        agenda.append(contato)

        continuar = input("\nDeseja cadastrar uma nova pessoa? (S/N): ").strip().upper()
        if continuar != 'S':
            break

    
    print("\n=== Contatos Cadastrados ===")
    for c in agenda:
        print(f"Nome: {c['nome']}")
        print(f"Endereço: {c['endereco']}")
        print(f"DD: {c['dd']}")
        print(f"Telefone: {c['telefone']}")
        print("-" * 30)

    
    with open("agenda.txt", "w", encoding="utf-8") as arquivo:
        for c in agenda:
            arquivo.write(f"Nome: {c['nome']}\n")
            arquivo.write(f"Endereço: {c['endereco']}\n")
            arquivo.write(f"DD: {c['dd']}\n")
            arquivo.write(f"Telefone: {c['telefone']}\n\n")

    print("\nDados salvos com sucesso no arquivo 'agenda.txt'!")

    
    print("\n=== Pesquisa de Contato ===")
    nome_busca = input("Digite o nome da pessoa para pesquisa: ").strip()
    encontrado = False

    for c in agenda:
        
        if c["nome"].lower() == nome_busca.lower():
            print(f"DD: {c['dd']}")
            print(f"Telefone: {c['telefone']}")
            encontrado = True
            break

    if not encontrado:
        print("Contato não encontrado")

if __name__ == "__main__":
    main()
