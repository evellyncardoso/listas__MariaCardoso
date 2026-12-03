def filtrar_tempos(tempos, limite_inferior, limite_superior):
    """Retorna os tempos que estão dentro dos limites informados."""
    
    resultado = []

    for tempo in tempos:
        if tempo >= limite_inferior and tempo <= limite_superior:
            resultado.append(tempo)

    return resultado


tempos = [15, 22, 35, 48, 60, 75, 90, 120]
limite_inferior = 35
limite_superior = 75

resultado = filtrar_tempos(
    tempos,
    limite_inferior,
    limite_superior
)

print(resultado)