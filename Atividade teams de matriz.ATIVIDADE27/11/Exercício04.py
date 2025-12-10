# Criar matriz 5x5 com zeros
matriz = [[0 for _ in range(5)] for _ in range(5)]

# Preencher diagonal principal com 1
for i in range(5):
    matriz[i][i] = 1

# Exibir matriz
for linha in matriz:
    print(linha)

