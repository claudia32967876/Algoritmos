#4ª Questão: Vetor / Array (Lista em Python) 


Temperatura=[28.5, 30.1, 26.9, 31.8, 27.5, 29.3, 32.0, 25.8]

dias_acima_29=0
for Temperatura in Temperatura:
    if Temperatura>29.0:
        dias_acima_29+=1

print("Temperatura registradas:",Temperatura) 

print("número de dias com Temperaturas acima de 29.0°C:", dias_acima_29)


