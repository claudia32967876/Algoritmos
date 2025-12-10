tamanho = float(input("informe o tamanho do arquivo (MB): "))
velocidade_link = int(input("informe a velocidade do seu link de internet (Mbps): "))

tamanho_em_Mbits = tamanho * 8
tempo_em_s = tamanho_em_Mbits / velocidade_link
tempo_em_m = tempo_em_s / 60

print("para baixar um arquivo de", tamanho, "MB, você irá precisar aguardar", tempo_em_m, "minutos.")