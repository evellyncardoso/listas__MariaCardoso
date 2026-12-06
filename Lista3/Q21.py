TOTAL_QUESTOES = 25
gabarito = []
respostas_aluno = []

print("--- CADASTRO DO GABARITO ---")
for i in range(TOTAL_QUESTOES):
    while True:
        resp = input(f"Gabarito da questão {i + 1} (A, B, C, D ou E): ").strip().upper()
        if resp in ['A', 'B', 'C', 'D', 'E']:
            gabarito.append(resp)
            break
        print("Alternativa inválida! Digite apenas A, B, C, D ou E.")

print("\n--- RESPOSTAS DO ESTUDANTE ---")
for i in range(TOTAL_QUESTOES):
    while True:
        resp = input(f"Resposta do aluno na questão {i + 1} (A, B, C, D ou E): ").strip().upper()
        if resp in ['A', 'B', 'C', 'D', 'E']:
            respostas_aluno.append(resp)
            break
        print("Alternativa inválida! Digite apenas A, B, C, D ou E.")

acertos = 0
for i in range(TOTAL_QUESTOES):
    if gabarito[i] == respostas_aluno[i]:
        acertos += 1

erros = TOTAL_QUESTOES - acertos
percentual = (acertos / TOTAL_QUESTOES) * 100

print("\n--- RESULTADO FINAL ---")
print(f"Quantidade de acertos: {acertos}")
print(f"Quantidade de erros: {erros}")
print(f"Percentual de aproveitamento: {percentual:.1f}%")
