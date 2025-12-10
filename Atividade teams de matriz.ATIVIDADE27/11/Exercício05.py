m = [[int(input(f"[{i},{j}]: ")) for j in range(5)] for i in range(5)]
x = int(input("Valor a buscar: "))
posicoes = [(i, j) for i in range(5) for j in range(5) if m[i][j] == x]

if posicoes:
    for i, j in posicoes:
        print(f"Encontrado em [{i},{j}]")
else:
    print("Não encontrado")
