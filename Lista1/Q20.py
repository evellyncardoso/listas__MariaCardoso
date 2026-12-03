from datetime import datetime
ano_atual=datetime.now().year
nome=input("Digite o nome do participante:")
ano_nascimento=int(input("Digite o ano de nascimento:"))
idade=ano_atual-ano_nascimento
if idade>+ 18:
    situacao= "Pode entrar desacompanhado(a)."
else:
    situacao="Precisa estar acompanhado(a) por um responsável."

print("\n---Comprovante de acesso---")
print(f"Nome:{nome}")
print(f"idade: {idade} anos")
print(f"Situacao: {situacao}")