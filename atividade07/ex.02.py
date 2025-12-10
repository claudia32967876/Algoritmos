# Verifica se um número é Par ou Ímpar

# Solicita ao usuário que digite um número inteiro
numero = int(input("Digite um número inteiro: "))

# Verifica se o número é par ou ímpar usando o operador %
if numero % 2 == 0:
    print("O número é par.")
else:
    print("O número é ímpar.")
