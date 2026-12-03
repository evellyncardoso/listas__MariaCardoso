usuario_correto="FESTOR"
senha_correta="D0m1No"
print("---sistema de autenticaçao---")
usuario_digitado=input("digite o usuario:")
senha_digitada=input("Digite a senha:")
if usuario_digitado==usuario_correto and senha_digitada==senha_correta:
    print("login realizado com sucesso.")
else:
    print("Usuario ou senha invalidos.")