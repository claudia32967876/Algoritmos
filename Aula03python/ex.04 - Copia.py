# Verificador e Classificador de Triângulos

# Solicita os três lados do triângulo
L1 = float(input("Digite o comprimento do primeiro lado: "))
L2 = float(input("Digite o comprimento do segundo lado: "))
L3 = float(input("Digite o comprimento do terceiro lado: "))

# Verifica se os lados formam um triângulo
if (L1 + L2 > L3) and (L1 + L3 > L2) and (L2 + L3 > L1):
    print("Os lados formam um triângulo!")

    # Classificação do triângulo
    if L1 == L2 == L3:
        print("Tipo: Equilátero 🟢 (três lados iguais)")
    elif L1 == L2 or L1 == L3 or L2 == L3:
        print("Tipo: Isósceles 🟡 (dois lados iguais)")
    else:
        print("Tipo: Escaleno 🔵 (três lados diferentes)")
else:
    print("Os valores informados não formam um triângulo ❌")
