#Nesta tarefa, você trabalhará em exercícios envolvendo vetores e matrizes. Você criará programas para analisar dados dos alunos e manipular estruturas matriciais.
idade=[]
altura=[]
soma=0

for i in range (10):
    idade.append(int(input("informe a idade:")))
    altura.append(float(input("informe a altura:")))
    print()
    soma+=altura [i]
media=soma/10
cont_alunos=0
for i in range (10):
    if altura [i]<media and idade[i]>13:
        cont_alunos+=1
        print (f"Há{ cont_alunos } alunos abaixo da media de altuera de 13 anos:")