#5ª Questão: Matriz / Array Bidimensional (Lista de listas em Python) 

vendas = [ 

    [1200, 1500, 1000],  # Vendedor A 

    [2100, 1900, 2500],  # Vendedor B 

    [900, 1400, 1100]    # Vendedor C

] 

vendas_total_empresa=0

vendas_total_b=0

for i in range(len(vendas)):
    for j in range(len(vendas[i])):
        valor=vendas[i] [j]
        vendas_total_empresa+=valor
        if i ==1:
            vendas_total_empresa+=valor
            if i ==1:
                vendas_total_b+=valor
print("vendas total da empresa:", vendas_total_empresa)

print("vendas total do vendedor B:", vendas_total_b)



