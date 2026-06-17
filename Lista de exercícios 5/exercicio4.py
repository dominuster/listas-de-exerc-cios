# 4. Faça uma função que recebe um valor inteiro e verifica se o valor é 
# par ou ímpar. A função deve retornar um valor inteiro.

def verificar_par_ou_impar(valor):
	if valor % 2 == 0:
		print("O seu número é par.")
	else:
		print("O seu número é ímpar.")

valor = int(input("Insira um valor que você gostaria de saber se é ímpar ou par: "))
mostrar_par_ou_ímpar = verificar_par_ou_impar(valor)