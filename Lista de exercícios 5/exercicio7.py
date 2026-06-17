# 7. Faça um algoritmo para ler um número até que o usuário opte por 
# terminar a entrada dos dados e, mostre na tela as seguintes 
# informações: a média dos números, o maior e o menor número.

# Variáveis base
qntd = 0
soma_para_media = 0
inicializar = True

while True:
	# Operações do programa
	valor = int(input("Insira um valor: "))
	soma_para_media += valor
	qntd += 1

	if inicializar:
		maximo = valor
		minimo = valor
		inicializar = False
	else:
		if valor > maximo:
			maximo = valor
		if valor < minimo:
			minimo = valor
		
	# Parte para encerramento ou continuação do programa
	fechar = input("Deseja continuar (S / N)? ").upper()
	if fechar == "N":
		print("Fechando programa...")
		break

# Variável operadora
media = soma_para_media / qntd

# Resultado final
print(f"O menor número foi: {minimo}.")
print(f"O maior número foi {maximo}.")
print(f"A média dos números foi {media}.")

        