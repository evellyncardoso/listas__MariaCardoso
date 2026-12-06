def cadastrar_linguagens(nome_aluno):
    linguagens = set()
    print(f"\n--- Cadastro de linguagens do {nome_aluno} ---")
    print("Digite 'sair' para encerrar o cadastro deste aluno.")
                    
    while True:
        lang = input("Informe uma linguagem de programação: ").strip()
        if lang.lower() == 'sair':
            break
        if lang:
                                                                                                                                                          
            linguagens.add(lang.capitalize())
                                                                                                
    return linguagens

                                                                                                    
aluno_a = cadastrar_linguagens("Aluno A")
aluno_b = cadastrar_linguagens("Aluno B")

                                                                                                    
ambos = aluno_a.intersection(aluno_b)        
pelo_menos_um = aluno_a.union(aluno_b)       
apenas_a = aluno_a.difference(aluno_b)       
total_diferentes = len(pelo_menos_um)        

                                                                                                    
print("\n" + "="*40)
print("RESULTADOS DA PESQUISA")
print("="*40)
print(f"Linguagens do Aluno A: {aluno_a if aluno_a else 'Nenhuma'}")
print(f"Linguagens do Aluno B: {aluno_b if aluno_b else 'Nenhuma'}")
print(f"Conhecidas por ambos (Interseção): {ambos if ambos else 'Nenhuma'}")
print(f"Conhecidas por pelo menos um (União): {pelo_menos_um if pelo_menos_um else 'Nenhuma'}")
print(f"Conhecidas apenas pelo Aluno A (Diferença): {apenas_a if apenas_a else 'Nenhuma'}")
print(f"Quantidade de linguagens diferentes identificadas: {total_diferentes}")
