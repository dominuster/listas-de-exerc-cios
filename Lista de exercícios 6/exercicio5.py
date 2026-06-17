# 5. Dado as listas A e B de tamanho 6 e do tipo float faça um programa em C que, 
# utilizando um laço de repetição, e, utilizando outro laço, inicialize os valores de ambas 
# as listas, some os valores posição por posição e guarde o novo valor na lista A.

# Variáveis base
listaA = [1, 2, 3, 4, 5, 6]
listaB = [1, 2, 3, 4, 5, 6]

listaC = [0, 0, 0, 0, 0, 0]

for i in range (6):
    listaC[i] = listaA[i] + listaB[i]

print(listaC)

