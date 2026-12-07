def exibir_menu():
    print("\n=== SISTEMA DE MANUTENÇÃO DE TI ===")
    print("1. Cadastrar equipamento (Create)")
    print("2. Listar equipamentos (Read)")
    print("3. Atualizar equipamento (Update)")
    print("4. Excluir equipamento (Delete)")
    print("5. Exibir equipamento com maior custo")
    print("0. Sair")


def cadastrar_equipamento(equipamentos):
    print("\n--- Cadastrar Equipamento ---")
    nome = input("Nome do equipamento: ").strip()
    if not nome:
        print("Erro: O nome do equipamento não pode ser vazio.")
        return

    try:
        custo = float(
            input("Custo estimado do reparo (R$): ").replace(",", ".")
        )
        if custo < 0:
            print("Erro: O custo não pode ser negativo.")
            return
    except ValueError:
        print("Erro: Digite um valor numérico válido para o custo.")
        return

    equipamentos.append({"nome": nome, "custo": custo})
    print(f"Equipamento '{nome}' cadastrado com sucesso!")


def listar_equipamentos(equipamentos):
    print("\n--- Lista de Equipamentos ---")
    if not equipamentos:
        print("Nenhum equipamento cadastrado no momento.")
        return False

    for i, eq in enumerate(equipamentos, start=1):
        print(f"{i}. {eq['nome']} | Custo estimado: R$ {eq['custo']:.2f}")
    return True


def atualizar_equipamento(equipamentos):
    print("\n--- Atualizar Equipamento ---")
    if not listar_equipamentos(equipamentos):
        return

    try:
        indice = (
            int(input("\nDigite o número do equipamento que deseja atualizar: "))
            - 1
        )
        if 0 <= indice < len(equipamentos):
            atual = equipamentos[indice]
            novo_nome = input(
                f"Novo nome (Enter para manter '{atual['nome']}'): "
            ).strip()
            novo_custo_str = (
                input(
                    f"Novo custo (Enter para manter R$ {atual['custo']:.2f}): "
                )
                .strip()
                .replace(",", ".")
            )

            if novo_nome:
                atual["nome"] = novo_nome

            if novo_custo_str:
                novo_custo = float(novo_custo_str)
                if novo_custo < 0:
                    print(
                        "Erro: O custo não pode ser negativo. Custo anterior"
                        " mantido."
                    )
                else:
                    atual["custo"] = novo_custo

            print("Equipamento atualizado com sucesso!")
        else:
            print("Erro: Número de equipamento inválido.")
    except ValueError:
        print("Erro: Entrada inválida. Operação cancelada.")


def excluir_equipamento(equipamentos):
    print("\n--- Excluir Equipamento ---")
    if not listar_equipamentos(equipamentos):
        return

    try:
        indice = (
            int(input("\nDigite o número do equipamento que deseja excluir: "))
            - 1
        )
        if 0 <= indice < len(equipamentos):
            removido = equipamentos.pop(indice)
            print(f"Equipamento '{removido['nome']}' excluído com sucesso!")
        else:
            print("Erro: Número de equipamento inválido.")
    except ValueError:
        print("Erro: Digite um número válido.")


def maior_custo(equipamentos):
    print("\n--- Equipamento com Maior Custo ---")
    if not equipamentos:
        print("Nenhum equipamento cadastrado para análise.")
        return

    mais_caro = max(equipamentos, key=lambda eq: eq["custo"])
    print(f"Equipamento: {mais_caro['nome']}")
    print(f"Custo estimado: R$ {mais_caro['custo']:.2f}")


def main():
    equipamentos = []

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_equipamento(equipamentos)
        elif opcao == "2":
            listar_equipamentos(equipamentos)
        elif opcao == "3":
            atualizar_equipamento(equipamentos)
        elif opcao == "4":
            excluir_equipamento(equipamentos)
        elif opcao == "5":
            maior_custo(equipamentos)
        elif opcao == "0":
            print("Encerrando o sistema...")
            break
        else:
            print("Opção inválida! Tente novamente.")


if __name__ == "__main__":
    main()
