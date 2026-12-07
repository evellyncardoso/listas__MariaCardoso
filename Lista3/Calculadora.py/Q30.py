# Arquivo: calculadora.py

# Importa as funções do arquivo calc.py dentro da pasta funcoes
from funcoes.calc import (
    somar,
    subtrair,
    multiplicar,
    dividir,
    potenciar,
    raiz_quadrada
)

def exibir_menu():
    """Exibe as opções disponíveis na calculadora."""
    print("\n=== CALCULADORA PYTHON ===")
    print("1. Soma (+)")
    print("2. Subtração (-)")
    print("3. Multiplicação (*)")
    print("4. Divisão (/)")
    print("5. Potenciação (^)")
    print("6. Raiz Quadrada (√)")
    print("0. Sair")
    print("==========================")

def iniciar_calculadora():
    """Controla o fluxo principal do programa."""
    while True:
        exibir_menu()
        opcao = input("Escolha o número da operação desejada: ")

        # Encerra o programa se o usuário escolher 0
        if opcao == '0':
            print("Encerrando a calculadora. Até logo!")
            break

        # Verifica se a opção é válida antes de pedir os números
        if opcao not in ['1', '2', '3', '4', '5', '6']:
            print("Opção inválida! Tente novamente.")
            continue

        # Tratamento de erro caso o usuário digite letras em vez de números
        try:
            # A raiz quadrada precisa de apenas um número
            if opcao == '6':
                num = float(input("Digite o número para calcular a raiz quadrada: "))
                resultado = raiz_quadrada(num)
            else:
                # As outras 5 operações precisam de dois números
                num1 = float(input("Digite o primeiro número: "))
                num2 = float(input("Digite o segundo número: "))

                if opcao == '1':
                    resultado = somar(num1, num2)
                elif opcao == '2':
                    resultado = subtrair(num1, num2)
                elif opcao == '3':
                    resultado = multiplicar(num1, num2)
                elif opcao == '4':
                    resultado = dividir(num1, num2)
                elif opcao == '5':
                    resultado = potenciar(num1, num2)

            # Exibe o resultado formatado
            print(f"\n>>> Resultado: {resultado}")

        except ValueError:
            print("\nErro: Por favor, digite apenas valores numéricos válidos.")

# Garante que a calculadora só inicie se este arquivo for executado diretamente
if __name__ == "__main__":
    iniciar_calculadora()
