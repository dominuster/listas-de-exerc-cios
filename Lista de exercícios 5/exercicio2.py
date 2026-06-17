# 2. Desenvolva um programa que simule as operações básicas de um 
# caixa eletrônico. O cliente começa com um saldo de R$ 0,00. O 
# programa deve exibir um menu contínuo com as seguintes regras:

# • O menu deve ter 4 opções: Ver Saldo, Depositar, Sacar e Sair.

# • Crie uma função para o depósito e outra para o saque. Ambas 
# devem receber o saldo atual e o valor da operação. Obs: 
# devem retornar o saldo atualizado.

# • A função de saque não pode permitir que o usuário saque um 
# valor maior do que ele tem na conta (deve exibir uma 
# mensagem de erro). 

# • Valores de depósito e saque não podem ser negativos
saldo = 0 

def depositar_dinheiro(deposito, saldo):
	saldo += deposito
	print(f"Saldo disponível: {saldo}.\n")
	return saldo

def sacar_dinheiro(saque, saldo):
	saldo -= saque
	print(f"Saldo disponível: {saldo}\n")
	return saldo

while True:
	opcoes =  int(input("Insira uma das opções abaixo (número): \n1 - Ver Saldo; \n2 - Depositar; \n3 - Sacar; \n4 - Sair "))
	match opcoes:
		case 1:
			print(f"\nSaldo disponível: {saldo}\n") # Certo
		case 2:
			quantidade_depositada = int(input("Insira a quantidade que deseja depositar"))
			if quantidade_depositada < 0:
				print("Você não pode depositar números negativos!")
			else:
				saldo = depositar_dinheiro(quantidade_depositada, saldo)
		case 3:
			quantidade_sacada = int(input("Insira a quantidade que gostaria de sacar: "))
			if quantidade_sacada < 0:
				print("Você não pode sacar valores negativos.") 
			elif quantidade_sacada > saldo:
				print("Você não pode sacar um valor maior do que tem! Tente novamente.")
			else:
				saldo = sacar_dinheiro(quantidade_sacada, saldo)
		case 4:
			print("Fechando programa....") # Certo
			break
