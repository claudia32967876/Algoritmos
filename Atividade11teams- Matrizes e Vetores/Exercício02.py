# CORREÇÃO DO EXERCÍCIO Transpondo uma Matriz

A = [[1,2,3],
    [4,5,6]]

A_T=[]
linhas= len(A)
colunas= len(A[0])

linha_inteira =[]

for i in range(colunas):
    for j in range(linhas):
        linha_inteira.append(0)
    A_T.append(linha_inteira)
    linha_inteira = []

for i in range(len(A_T)):
    for j in range(len(A_T[0])):
        A_T[i][j] = A[j][i]

for i in range(len(A)):
    print(A[i])
print ("-----------")
for i in range(len(A_T)):
    print(A_T[i])

    





 



