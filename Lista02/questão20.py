def exibir_nome_do_programa():
    """Exibe o nome do Sistema de Gerenciamento Academico."""
    print("=" * 40)
    print("Sistema de Gerenciamento Academico")
    print("=" * 40)
def exibir_menu():
    """Exibe as opções disponíveis no sistema."""
    print("\n1. Cadastrar aluno")
    print("2. Listar alunos")
    print("3. Alterar situação do aluno")
    print("0. Sair")
def cadastrar_aluno():
    """Exibe a mensagem de cadastro do aluno."""
    print("Opção Cadastrar aluno selecionada.")
def listar_alunos():
    """Exibe a mensagem de listagem dos alunos."""
    print("Opção Listar alunos selecionada.")
def alterar_situacao_aluno():
    """Exibe a mensagem de alteração da situação do aluno."""
    print("Opção Alterar situação do aluno selecionada.")
def opcao_invalida():
    """Exibe a mensagem de opção inválida."""
    print("Opção inválida. Por favor, selecione uma opção válida.")
def finalizar_programa():
    """Exibe a mensagem de finalização do programa."""
    print("Programa finalizado. Até logo!")
def main():
    """Coordena a execução do Sistema de Gerenciamento Academico."""
    exibir_nome_do_programa()
    while True:
        exibir_menu()
        opcao = input("Digite a opção desejada: ")
        if opcao == "1":
          cadastrar_aluno()
        elif opcao == "2":
          listar_alunos()
        elif opcao == "3":
          alterar_situacao_aluno()
        elif opcao == "0":
          finalizar_programa()
          break
        else:
         opcao_invalida()
main()