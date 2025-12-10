contador = 0

for i in range(4):
    for j in range(4):
        valor = int(input(f"Digite o valor [{i},{j}]: "))
        if valor > 10:
            contador += 1

print("\nQuantidade de valores maiores que 10:", contador)