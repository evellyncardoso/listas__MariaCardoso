import csv

def main():
    estudantes = []
    pesos = [3, 4, 3]
    soma_pesos = sum(pesos)

    for i in range(1, 11):
        print(f"\n--- Dados do {i}º Estudante ---")
        nome = input("Nome do estudante: ").strip()
                                            
        notas = []
        for j in range(1, 4):
             while True:
                 try:
                   nota = float(input(f"Nota da Avaliação {j} (peso {pesos[j-1]}): "))
                   if 0 <= nota <= 10:
                    notas.append(nota)
                    break
                   else:
                    print("Erro: A nota deve estar entre 0 e 10.")
                 except ValueError:
                   print("Erro: Digite um valor numérico válido.")
                                                                                                                                                                                                                                                  
             media = (notas[0] * pesos[0] + notas[1] * pesos[1] + notas[2] * pesos[2]) / soma_pesos

             estudantes.append({
                "nome": nome,
                "nota1": notas[0],
                "nota2": notas[1],
                "nota3": notas[2],
                "media": round(media, 2)
})
                                                                                                                                                                                                                                                                                                                                                            
    print("\n" + "="*55)
    print("BOLETIM GERAL DA TURMA")
    print("="*55)
    for est in estudantes:
        print(f"Nome: {est['nome']} | N1: {est['nota1']:.1f} | N2: {est['nota2']:.1f} | "
              f"N3: {est['nota3']:.1f} | Média: {est['media']:.2f}")
                                                                                                                                                                                                                                                                                                                                                                                                       
    melhor_estudante = max(estudantes, key=lambda x: x["media"])
    print("\n" + "="*55)
    print(f"DESTAQUE DA TURMA: {melhor_estudante['nome']} com média {melhor_estudante['media']:.2f}")
    print("="*55)
                                                                                                                                                                                                                                                                                                                                                                                                                              
    nome_arquivo = "notas.csv"
    with open(nome_arquivo, mode="w", newline="", encoding="utf-8") as arquivo:
        colunas = ["Nome", "Avaliacao 1", "Avaliacao 2", "Avaliacao 3", "Media Ponderada"]
        escritor = csv.writer(arquivo, delimiter=";")
                                                                                                                                                                                                                                                                                                                                                                                                                                                              
        escritor.writerow(colunas)
        for est in estudantes:
            escritor.writerow([est["nome"], est["nota1"], est["nota2"], est["nota3"], est["media"]])

    print(f"\nDados salvos com sucesso no arquivo '{nome_arquivo}'.")

if __name__ == "__main__":
    main()
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  
