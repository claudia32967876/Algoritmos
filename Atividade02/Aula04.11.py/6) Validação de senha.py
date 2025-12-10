
#6) Validação de senha (versão simples)
senha_correta = "senac123"
tentativas = 0

while tentativas < 3:
    senha = input("Digite a senha: ")

    if senha == senha_correta:
        print("Acesso liberado!")
        break
    else:
        print("Senha inválida, tente novamente.")
        tentativas += 1

if tentativas == 3:
    print("Acesso bloqueado! Muitas tentativas erradas.")