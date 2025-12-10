# faça um programa que peça 5 números do usúario e imprima o maior desses número.

números=[]

maior =0


for i in range(5):
    números.append(int(input("insira um número:")))
    if números [i]> maior:

        maior = números [i]
        print (f" o maior números da lista {números}é  o maior {maior}.")


2