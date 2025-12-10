# Programa de Alistamento Militar

# Solicita sexo e altura do usuário
sexo = input("Digite seu sexo (M para masculino / F para feminino): ").upper()
altura = float(input("Digite sua altura em metros: "))

# Verifica se a pessoa está apta
if sexo == "M":
    if altura >= 1.70:
        print("Situação: Apta ✅")
    else:
        print("Situação: Inapta ❌")
elif sexo == "F":
    if altura >= 1.60:
        print("Situação: Apta ✅")
    else:
        print("Situação: Inapta ❌")
else:
    print("Sexo inválido. Digite M ou F.")