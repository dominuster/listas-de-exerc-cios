# 5. Faça uma função que verifique se um valor é perfeito ou não. Um valor é dito perfeito 
# quando ele é igual a soma dos seus divisores excetuando ele próprio. (Ex: 6 é perfeito, 
# 6 = 1 + 2 + 3, que são seus divisores). A função deve retornar o valor inteiro 1 para 
# verdadeiro e 0 caso contrário.

def verificar_num_perfeito(valor):
    soma = 0
    primeiro_divisor = 1
    while primeiro_divisor <= valor/2:
        if valor % primeiro_divisor == 0:
            soma += primeiro_divisor
        primeiro_divisor += 1
    if soma == valor:
        return "1"
    else:
        return "0"

valor = int(input("Insira o número do qual você gostaria saber se é perfeito ou não: "))
perfeito = verificar_num_perfeito(valor)
print(perfeito)


