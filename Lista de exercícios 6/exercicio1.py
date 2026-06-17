# 1. Faça um programa que carregue uma lista de seis elementos numéricos inteiros e 
# mostre: 
# a. A quantidade de números pares; 
# b. Quais são os números pares; 
# c. A quantidade de números ímpares; 
# d. Quais são os números ímpares.

# Varíaveis base
qntd_numeros_pares = 0
qntd_numeros_impares = 0

numeros_impares = []
numeros_pares = []

# Função
# def verificar_par_ou_impar(numero):
#     if numero % 2 == 0:
#         numeros_pares.append(numero)
#     else:
#         numeros_impares.append(numero)

for i in range(6):
    numero = int(input("Insira um número inteiro: "))
    if numero % 2 == 0:
        numeros_pares.append(numero)
        qntd_numeros_pares += 1
    else:
        qntd_numeros_impares += 1
        numeros_impares.append(numero)  
    # verificar_par_ou_impar(numero)

print(f"Os números que são pares são: {numeros_pares}\nQuantidade de números pares: {qntd_numeros_pares}\n")
print(f"Os números que são impares são: {numeros_impares}\nQuantidade de números impares: {qntd_numeros_impares}\n")




