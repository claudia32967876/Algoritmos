# Saldo inicial
saldo = 1500.00

# Solicita o valor do saque ao usuário
saque = float(input("Digite o valor que deseja sacar: R$ "))

# Verifica se o valor do saque é válido
if saque <= 0:
    print("Valor de saque inválido.")
# Verifica se o saldo é suficiente
elif saque > saldo:
    print("Saldo insuficiente para esta operação.")
# Realiza o saque
else:
    saldo -= saque
    print(f"Saque realizado com sucesso! Novo saldo: R$ {saldo:.2f}")
