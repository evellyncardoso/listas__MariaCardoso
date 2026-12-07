agenda = [
    {"nome": "Ana Silva", "telefone": "(74) 99911-2233"},
    {"nome": "Bruno Costa", "telefone": "(71) 98822-3344"},
    {"nome": "Carla Souza", "telefone": "(74) 99123-4567"},
    {"nome": "Diego Santos", "telefone": "(11) 97744-5566"},
    {"nome": "Elena Rocha", "telefone": "(74) 98100-1122"}
]

def buscar_por_ddd(agenda, ddd_buscado):
    encontrados = []
        ddd_limpo = ddd_buscado.strip().replace("(", "").replace(")", "")
    
    for contato in agenda:
        
        tel_limpo = "".join(filter(str.isdigit, contato["telefone"]))
        
        
        if tel_limpo.startswith(ddd_limpo):
            encontrados.append(contato["nome"])
            
    
    quantidade = len(encontrados)
    print(f"\nQuantidade de pessoas cadastradas no DDD {ddd_limpo}: {quantidade}")
    
    
    if quantidade > 0:
        print("Pessoas encontradas:")
        for nome in encontrados:
            print(f"- {nome}")
    else:
        print("Nenhum contato encontrado para esta região.")


ddd_usuario = input("Informe o DDD que deseja consultar (ex: 74): ")
buscar_por_ddd(agenda, ddd_usuario)
