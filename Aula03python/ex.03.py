# Calculadora de Média e Situação do Aluno

# Solicita as notas do usuário
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))

# Calcula a média aritmética
media = (nota1 + nota2) / 2

# Exibe a média calculada
print(f"Sua média é: {media:.1f}")

# Estrutura condicional usando if / elif / else
if media >= 7.0:
    print("Situação: Aprovado ✅")
elif media >= 5.0 and media <= 6.9:
    print("Situação: Recuperação ⚠️")
else:
    print("Situação: Reprovado ❌")
