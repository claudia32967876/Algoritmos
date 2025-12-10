#5) Analisando uma lista de valores

valores = []

for i in range(5):
    num = int(input(f"Digite o {i+1}º valor: "))
    valores.append(num)

maior = max(valores)
menor = min(valores)
media = sum(valores) / len(valores)

print("Maior valor:", maior)
print("Menor valor:", menor)
print("Média dos valores:", media)