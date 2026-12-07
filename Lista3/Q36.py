import csv
import os

ARQUIVO_CSV = "equipamentos_manutencao.csv"

def carregar_dados(nome_arquivo=ARQUIVO_CSV):
    """Carrega os equipamentos do arquivo CSV ao iniciar o sistema."""
    equipamentos = []
    if not os.path.exists(nome_arquivo):
        return equipamentos

    with open(nome_arquivo, mode="r", encoding="utf-8", newline="") as arquivo:
        leitor = csv.DictReader(arquivo)
        for linha in leitor:
            equipamentos.append({
                "nome": linha["nome"],
                "custo": float(linha["custo"])
            })
    return equipamentos


def salvar_dados(equipamentos, nome_arquivo=ARQUIVO_CSV):
    """Salva a lista atual de equipamentos no arquivo CSV."""
    with open(nome_arquivo, mode="w", encoding="utf-8", newline="") as arquivo:
        campos = ["nome", "custo"]
        escritor = csv.DictWriter(arquivo, fieldnames=campos)
        escritor.writeheader()
        escritor.writerows(equipamentos)
    print("Dados salvos com sucesso no arquivo CSV!")


def cadastrar_equipamento(equipamentos):
    """Adiciona um novo equipamento e seu custo estimado à lista."""
    print("\n--- Cadastrar Equipamento ---")
    nome = input("Nome do equipamento: ").strip()
    if not nome:
        print("Erro: O nome não pode ficar vazio.")
        return

    try:
        custo = float(input("Custo estimado de reparo (R$): ").replace(",", "."))
        if custo < 0:
            print("Erro: O custo não pode ser negativo.")
            return
    except ValueError:
        print("Erro: Digite um valor numérico válido para o custo.")
        return

    equipamentos.append({"nome": nome, "custo": custo})
    print(f"Equipamento '{nome}' cadastrado com sucesso!")


def listar_equipamentos(equipamentos):
    """Exibe todos os equipamentos cadastrados com seus índices."""
    print("\n--- Lista de Equipamentos ---")
    if not equipamentos:
        print("Nenhum equipamento cadastrado no momento.")
        return

    for idx, item in enumerate(equipamentos, start=1):
        print(f"{idx}. {item['nome']} - Custo estimado: R$ {item['custo']:.2f}")


def atualizar_equipamento(equipamentos):
    """Atualiza o nome e/ou custo de um equipamento existente."""
    listar_equipamentos(equipamentos)
    if not equipamentos:
        return

    try:
        indice = int(input("\nDigite o número do equipamento que deseja atualizar: ")) - 1
        if indice < 0 or indice >= len(equipamentos):
            print("Erro: Número de equipamento inválido.")
            return
    except ValueError:
        print("Erro: Digite um número válido.")
        return

    equipamento = equipamentos[indice]
    print(f"Editando '{equipamento['nome']}' (deixe em branco para manter o valor atual):")

    novo_nome = input(f"Novo nome [{equipamento['nome']}]: ").strip()
    if novo_nome:
        equipamento["nome"] = novo_nome

    novo_custo_str = input(f"Novo custo [{equipamento['custo']:.2f}]: ").strip().replace(",", ".")
    if novo_custo_str:
        try:
            novo_custo = float(novo_custo_str)
            if novo_custo >= 0:
                equipamento["custo"] = novo_custo
            else:
                print("Aviso: Custo negativo ignorado. O valor anterior foi mantido.")
        except ValueError:
            print("Aviso: Valor inválido ignorado. O custo anterior foi mantido.")

    print("Equipamento atualizado com sucesso!")


def excluir_equipamento(equipamentos):
    """Remove um equipamento cadastrado da lista."""
    listar_equipamentos(equipamentos)
    if not equipamentos:
        return

    try:
        indice = int(input("\nDigite o número do equipamento que deseja excluir: ")) - 1
        if indice < 0 or indice >= len(equipamentos):
            print("Erro: Número de equipamento inválido.")
            return
    except ValueError:
        print("Erro: Digite um número válido.")
        return

    removido = equipamentos.pop(indice)
    print(f"Equipamento '{removido['nome']}' removido com sucesso!")


def exibir_maior_custo(equipamentos):
    """Encontra e exibe o equipamento com o maior custo de reparo."""
    print("\n--- Equipamento com Maior Custo de Reparo ---")
    if not equipamentos:
        print("Nenhum equipamento cadastrado para análise.")
        return

    mais_caro = max(equipamentos, key=lambda item: item["custo"])
    print(f"Equipamento: {mais_caro['nome']} | Custo: R$ {mais_caro['custo']:.2f}")


def exibir_menu():
    """Exibe as opções do sistema e retorna a escolha do usuário."""
    print("\n" + "=" * 40)
    print("   SISTEMA DE MANUTENÇÃO - SETOR DE TI")
    print("=" * 40)
    print("1. Cadastrar novo equipamento")
    print("2. Listar todos os equipamentos")
    print("3. Atualizar equipamento")
    print("4. Excluir equipamento")
    print("5. Exibir equipamento com maior custo")
    print("6. Salvar dados no arquivo CSV")
    print("0. Salvar e Sair")
    return input("Escolha uma opção: ").strip()


def main():
    """Função principal que controla o fluxo do programa."""
    equipamentos = carregar_dados()
    print(f"Sistema iniciado. {len(equipamentos)} registro(s) carregado(s).")

    while True:
        opcao = exibir_menu()

        if opcao == "1":
            cadastrar_equipamento(equipamentos)
        elif opcao == "2":
            listar_equipamentos(equipamentos)
        elif opcao == "3":
            atualizar_equipamento(equipamentos)
        elif opcao == "4":
            excluir_equipamento(equipamentos)
        elif opcao == "5":
            exibir_maior_custo(equipamentos)
        elif opcao == "6":
            salvar_dados(equipamentos)
        elif opcao == "0":
            salvar_dados(equipamentos)
            print("Encerrando o sistema. Até logo!")
            break
        else:
            print("Opção inválida! Tente novamente.")


if __name__ == "__main__":
    main()
