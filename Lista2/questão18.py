inventario = {"001": {"equipamento": "notebook", "marca": "Dell", "situação": "funcionando"}, "002": {"equipamento": "impressora", "marca": "HP", "situação": "manutenção"}, "003": {"equipamento": "monitor", "marca": "Samsung", "situação": "funcionando"}}
for patrimonio, equipamento in inventario.items():
    print("Patrimonio:", patrimonio)
    print("Equipamento:", equipamento["equipamento"])
    print("Marca:", equipamento["marca"])
    print("Situação:", equipamento["situação"])
    print()