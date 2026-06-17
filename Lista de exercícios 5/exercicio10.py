# 10. Suponha que serão digitados 100 números inteiros via teclado, faça 
# um algoritmo para: 
# a. Somar os números positivos 
# b. Contar os números negativos. 
# c. A média dos números negativos e a média dos números 
# positivos. 
# d. A diferença entre o total de números positivos e negativos.

# Funções
def calcular_media(valor_total, qntd_total):
    media = valor_total / qntd_total
    return media

# Variáveis base
total_positivos = 0
total_negativos = 0

qntd_positivo = 0
qntd_negativo = 0


for i in range(1, 5, 1):
    print(f"Você está no seu {i}º valor.")
    num = int(input("Insira um número inteiro: "))
    if num >= 0:
        total_positivos += num
        qntd_positivo += 1
    if num < 0:
        total_negativos += num
        qntd_negativo += 1

# Variáveis operadoras
media_positivos = calcular_media(total_positivos, qntd_positivo)
media_negativos = calcular_media(total_negativos, qntd_negativo)
dif_positivos_negativos = total_positivos + total_negativos

print(f"A média dos números positivos é: {media_positivos}")
print(f"A média dos números negativos é: {media_negativos}")
print(f"A diferença entre o total de números positivos e negativos é de: {dif_positivos_negativos}.")


    
    


    
    