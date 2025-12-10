# Solicita a idade do usuário
idade = int(input("Digite sua idade: "))

# Verifica a situação do voto
if idade < 16:
    print("Você ainda não pode votar.")
elif 16 <= idade < 18 or idade >= 70:
    print("Seu voto é opcional.")
else:  # idade entre 18 e 69
    print("Seu voto é obrigatório.")
