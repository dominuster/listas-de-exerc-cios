# 4. Dado uma lista A de tamanho 8 e do tipo inteiro faça um programa em Python que, 
# utilizando um laço de repetição, receba os valores de entrada e, utilizando outro laço 
# de repetição, verifique qual o maior valor da lista e apresente esse valor. 

listaA = []
maior_valor = 0

for i in range(8):
    valor_inteiro = int(input("Insira um valor inteiro: "))
    if valor_inteiro > maior_valor:
        maior_valor = valor_inteiro
    listaA.append(valor_inteiro)

print(listaA)
print(maior_valor)


    