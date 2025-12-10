#2ª Questão: Estruturas Condicionais e Operadores Lógicos 


nivel_acesso=input("digite seu nivel de acesso(administrador ou premium):")

pontuação=float(input("digite sua pontuação:"))
if pontuação<=750:
    print("acesso liberado.")
elif nivel_acesso=="administrador"or nivel_acesso=="premium":
    print("acesso liberado.bem-vindo(a)!")
else:
    print("acesso negado:nivel de acesso não autorizado")


       
   


 
