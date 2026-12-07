# funcoes/calc.py
import math

def somar(a, b):
    """Retorna a soma de dois números."""
    return a + b

def subtrair(a, b):
    """Retorna a subtração do primeiro número pelo segundo."""
    return a - b

def multiplicar(a, b):
    """Retorna o produto de dois números."""
    return a * b

def dividir(a, b):
    """Retorna a divisão do primeiro número pelo segundo, tratando divisão por zero."""
    if b == 0:
        return "Erro: Não é possível dividir por zero."
    return a / b

def potenciar(base, expoente):
    """Retorna a base elevada ao expoente."""
    return base ** expoente

def raiz_quadrada(numero):
    """Retorna a raiz quadrada de um número, tratando números negativos."""
    if numero < 0:
        return "Erro: Não existe raiz real de número negativo."
    return math.sqrt(numero)

def exibir_resultado(operacao, resultado):
    """Exibe o resultado formatado na tela."""
    print("-" * 35)
    print(f"Operação escolhida: {operacao}")
    print(f"Resultado: {resultado}")
    print("-" * 35)
