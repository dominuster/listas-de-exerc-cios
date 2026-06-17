# 2. Faça um programa que carregue uma lista com oito números inteiros e mostre: 
# a. Os números múltiplos de dois; 
# b. Os números múltiplos de três;

# Variáveis base
numeros_multiplos_3 = []
numeros_multiplos_2 = []

for i in range(6):
    numero = int(input("Insira um número: "))
    if numero % 3 == 0:
        numeros_multiplos_3.append(numero)

    if numero % 2 == 0:
        numeros_multiplos_2.append(numero)

    # if numero % 2 == 0 and numero % 3 == 0:
    #     numeros_multiplos_2.append(numero)
    #     numeros_multiplos_3.append(numero)

    # if numero % 3 == 0 and numero % 2 == 0:
    #     numeros_multiplos_3.append(numero)
    #     numeros_multiplos_2.append(numero)

print(f"Números múltiplos de 2: {numeros_multiplos_2}\nNúmeros múltiplos de 3: {numeros_multiplos_3}")
