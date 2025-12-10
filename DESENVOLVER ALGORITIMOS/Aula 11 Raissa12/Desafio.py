senha_certa = 0 #valor inicial errado  - FALSO
 
while senha_certa == 0:
  senha = input("Crie sua senha: ")
 
  tem_maiuscula = 0
  tem_numero = 0
 
  for letra in senha:
    if letra >= "A":
      if letra <= "Z":
        tem_maiuscula = 1
 
    if letra >= "0":
      if letra <= "9":
        tem_numero = 1
 
  if tem_maiuscula == 1:
     if tem_numero == 1:
      print("Senha cadastrada com sucesso!! ")
      senha_certa = 1
     else:
      print("falta um numero na senha.")
  else:
    print("falta letra MAIUSCULA na senha!")

    
       






