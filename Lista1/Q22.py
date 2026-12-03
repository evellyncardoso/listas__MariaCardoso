nota1=float(input("digite a primeira nota:"))
nota2=float(input("Digite a segunda nota:"))
media=(nota1+nota2)/2
if media>= 6.0:
    situacao="Aprovado"
else:
    situacao="reprovado"
print(f"\n sua media final: {media:.1f}")
print(f"sua situacao academica: {situacao}")