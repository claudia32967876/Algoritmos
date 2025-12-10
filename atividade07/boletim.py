# Exercício 4: Acesso Direto em Listas

# Dados das notas
notas_mat = [8.0, 7.5, 9.0, 6.5]
notas_port = [7.0, 8.5, 6.0, 9.0]
notas_hist = [7.2, 8.0, 6.2, 8.1]
notas_geo = [6.7, 8.5, 6.8, 9.4]

# Média de Matemática (sem usar sum() nem len())
media_mat = (notas_mat[0] + notas_mat[1] + notas_mat[2] + notas_mat[3]) / 4.0

# Média de Português
media_port = (notas_port[0] + notas_port[1] + notas_port[2] + notas_port[3]) / 4.0

# Média de História
media_hist = (notas_hist[0] + notas_hist[1] + notas_hist[2] + notas_hist[3]) / 4.0

# Média de Geografia
media_geo = (notas_geo[0] + notas_geo[1] + notas_geo[2] + notas_geo[3]) / 4.0

# Lista de médias
medias_finais = [media_mat, media_port, media_hist, media_geo]

# Coeficiente de Rendimento Escolar (CRE)
cre_final = (medias_finais[0] + medias_finais[1] + medias_finais[2] + medias_finais[3]) / 4.0

# Apresentação dos resultados
print("Média de Matemática:", media_mat)
print("Média de Português:", media_port)
print("Média de História:", media_hist)
print("Média de Geografia:", media_geo)
print("Coeficiente de Rendimento Escolar (CRE):", cre_final)
