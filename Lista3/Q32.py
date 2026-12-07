cavaleiros = ["Aiolia", "Shaka", "Mu", "Milo", "Camus"]

print(f"Quantidade inicial de Cavaleiros: {len(cavaleiros)}")

cavaleiros.append("Aiolos")

cavaleiros.insert(0, "Dohko")

cavaleiros.remove("Milo")

removido = cavaleiros.pop()
print(f"Cavaleiro removido do final da lista: {removido}")

print(f"Primeiro Cavaleiro da lista: {cavaleiros[0]}")

cavaleiros.sort()

print("\nCavaleiros que participarão da batalha:")
for cavaleiro in cavaleiros:
    print(f"- {cavaleiro}")

print(f"\nQuantidade de Cavaleiros restantes: {len(cavaleiros)}")
