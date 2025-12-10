# Programa para verificar se um ano é bissexto

# Solicita o ano ao usuário
ano = int(input("Digite um ano (ex: 2024): "))

# Verifica se o ano é bissexto
if (ano % 400 == 0) or (ano % 4 == 0 and ano % 100 != 0):
    print(f"O ano {ano} é bissexto ✅")
else:
    print(f"O ano {ano} não é bissexto ❌")

