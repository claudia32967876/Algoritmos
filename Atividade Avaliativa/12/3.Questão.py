#3ª Questão: Laço de Repetição 

soma=0

for número in range(15,46):
    if número % 2!=0:
        soma+= número
print("soma usando for:", soma)

soma=0
número=15
while número<=45:
    if número %2 !=0:
        soma +=número
    número+=1

print("soma usando while:", soma)    
    