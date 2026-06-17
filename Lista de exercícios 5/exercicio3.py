# 3. Faça uma função que recebe um valor inteiro e verifica se o valor é 
# positivo ou negativo. A função deve retornar um valor inteiro.


def verificar_neg_posi(valor):
	if valor > 0:
		print("O seu valor é positivo.")
	else:
		print("O seu valor é negativo.")


valor = int(input("Insira o valor que será verificado se é positivo ou negativo: "))
verificacao_neg_pos = verificar_neg_posi(valor)

