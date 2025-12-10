# Programa de Cálculo de Desconto em Compras

# Solicita o valor total da compra
valor_compra = float(input("Digite o valor total da compra: R$ "))

# Solicita a forma de pagamento
print("Formas de pagamento:")
print("1 - À vista (10% de desconto)")
print("2 - Cartão de crédito (sem desconto)")
print("3 - Parcelado (5% de acréscimo)")
forma_pagamento = int(input("Escolha a forma de pagamento (1, 2 ou 3): "))

# Calcula o valor final
if forma_pagamento == 1:
    valor_final = valor_compra * 0.90  # desconto de 10%
elif forma_pagamento == 2:
    valor_final = valor_compra          # sem desconto
elif forma_pagamento == 3:
    valor_final = valor_compra * 1.05  # acréscimo de 5%
else:
    valor_final = None
    print("Opção inválida! Escolha 1, 2 ou 3.")

# Mostra o valor final se a opção for válida
if valor_final is not None:
    print(f"Valor final a ser pago: R$ {valor_final:.2f}")
