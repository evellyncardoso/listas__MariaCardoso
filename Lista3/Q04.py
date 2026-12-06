softwares = ["Google Chrome", "LibreOffice", "VLC Media Player", "GIMP", "VS Code"]

print("Lista original:", softwares)

novo_software = input("Digite o nome do novo software instalado: ")
softwares.append(novo_software)

softwares.pop(1)

print("Lista atualizada:", softwares)
