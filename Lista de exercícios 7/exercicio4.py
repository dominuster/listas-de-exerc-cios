# 4 - Crie um programa onde o usuário vai digitando os preços dos produtos que está 
# colocando no carrinho de supermercado. Armazene todos os preços em uma lista. O 
# cadastro termina quando o usuário digitar um valor negativo. 
# Cálculos exigidos: Calcule o valor total da compra. Se o cliente comprou mais de 10 
# itens no total, ele ganha um desconto fixo de 5% sobre o valor bruto. 
# Saída: Exiba a quantidade total de produtos comprados, o valor bruto, o valor do 
# desconto calculado e o valor final a ser pago.

valores_produtos = []
contagem_produtos = 0
i = 0

while True:
    valor = float(input(f"Insira o valor do {i + 1}º produto (digite um valor negativo para encerrar): "))
    if valor > 0:
        contagem_produtos += 1
        valores_produtos.append(valor)
    else:
        break

total_valores = sum(valores_produtos)


if contagem_produtos > 0:
    print(f"Quantidade de produtos comprados: {contagem_produtos}\nValor bruto: R${total_valores}")
    if contagem_produtos > 10:
        desconto_valores = total_valores * 0.05
        total_com_desconto = total_valores - (total_valores * 0.05)
        print(f"Valor de desconto: R${desconto_valores}\nValor a ser pago c/ desconto: {total_com_desconto}")
    else:
        print(f"Valor a ser pago: R${total_valores}")


