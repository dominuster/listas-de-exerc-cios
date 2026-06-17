# 2 - Um pequeno comércio quer analisar as movimentações do dia. Crie um programa 
# que receba várias entradas financeiras e armazene-as em uma única lista chamada 
# movimentações.  
# Valores positivos representam vendas (receitas) e valores negativos representam 
# pagamentos (despesas). Pare de registrar quando o usuário digitar 0. 
# Cálculos exigidos: Percorra a lista para calcular o total arrecadado (soma dos 
# positivos), o total gasto (soma dos negativos) e o saldo final do dia (receitas + 
# despesas). 
# Saída: Imprima um relatório financeiro simples mostrando esses três valores. Mostre 
# também uma mensagem de "Lucro" se o saldo for positivo, ou "Prejuízo" se for 
# negativo.

movimentacoes = []
receitas = []
despesas = []

while True:
    movimentacao = float(input("Insira o valor da operação (insira 0 para encerrar): "))
    if movimentacao != 0:
        movimentacoes.append(movimentacao)
        if movimentacao > 0:
            receitas.append(movimentacao)
        else:
            despesas.append(movimentacao)
    else:
        break

soma_receitas = sum(receitas)
soma_despesas = sum(despesas)

print(f"Total de receitas: {soma_receitas} ({receitas})")
print(f"Total de despesas: {soma_despesas} ({despesas})")
saldo_final = soma_receitas + soma_despesas
print(f"Saldo final: {saldo_final}")
if saldo_final > 0:
    print("Você teve lucro!")
else:
    print("Você teve prejuízos!")