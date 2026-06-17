# 5. Faça uma função que receba 3 valores inteiros por parâmetro e 
# imprima-os ordenados em ordem crescente. 

def separar_ordem_crescente(valor1, valor2, valor3):
	for i in range(3):
		if valor1 > valor2:
			valor2, valor1 = valor1, valor2

		if valor2 > valor3:
			valor3, valor2 = valor2, valor3

		if valor3 > valor1:
			valor1, valor3 = valor3, valor1

	print(valor1, valor2, valor3)

valor1 = int(input("Insira o primeiro valor: "))
valor2 = int(input("Insira o segundo valor: "))
valor3 = int(input("Insira o terceiro valor: "))

ordem_crescente = separar_ordem_crescente(valor1, valor2, valor3)