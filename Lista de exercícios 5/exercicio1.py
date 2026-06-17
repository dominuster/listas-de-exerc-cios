# 1. Crie um programa que exiba um menu interativo para o usuário com 
# opções de conversão de medidas.  
# O programa deve rodar continuamente até que o usuário escolha a 
# opção de sair. 
# O menu deve ter 3 opções: Converter Celsius para Fahrenheit, 
# Converter Metros para Centímetros e Sair. 
# Crie uma função específica para cada cálculo de conversão. 
# Se o usuário digitar uma opção que não existe, o programa deve 
# avisar que a opção é inválida e mostrar o menu novamente.

def converter_celsius(celsius):
	fahreinheit = (celsius * 1.8) + 32
	mostrar_fahrenheit = print(f"Convertido! {celsius} Celsius são {fahreinheit} fahrenheit.")
	return fahreinheit

def converter_metros_p_centimetros(metros):
	centimetros = metros * 100
	mostrar_centimetros = print(f"Convertido! {metros} metro(s) são {centimetros} centímetros.")
	return mostrar_centimetros

while True:
	opcoes =  int(input("Insira uma das opções abaixo (número): \n1 - Converter Celsius para Fahrenheit; \n2 - Converter metros para centímetros; \n3 - Sair "))
	match opcoes:
		case 1:
			quantos_celsius = float(input("Quantos celsius você gostaria que fossem convertidos para Fahrenheit? "))
			conversao_celsius = converter_celsius(quantos_celsius)
		case 2:
			quantos_metros = float(input("Quantos metros você gostaria que fossem convertidos para centímetros? "))
			conversao_metros = converter_metros_p_centimetros(quantos_metros)
		case 3:
			print("Fechando programa...")
			break
		case _:
			print("\nPor favor, insira uma opção válida.\n")

