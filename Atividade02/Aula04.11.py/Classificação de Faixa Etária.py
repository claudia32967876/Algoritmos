# Programa de Classificação de Faixa Etária

# Solicita a idade do usuário
idade = int(input("Digite sua idade: "))

# Verifica se a idade é válida
if idade < 0:
    print("Idade inválida, insira um valor positivo.")
else:
    # Classifica a faixa etária
    if idade <= 12:
        print("Faixa etária: Criança 👶")
    elif idade <= 17:
        print("Faixa etária: Adolescente 🧑")
    elif idade <= 25:
        print("Faixa etária: Adulto Jovem 🧑‍🎓")
    elif idade <= 59:
        print("Faixa etária: Adulto Pleno 🧑‍💼")
    else:
        print("Faixa etária: Idoso 👴")
