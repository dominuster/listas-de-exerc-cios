#5. Faça um algoritmo que leia 5 números e imprima quantos números maiores que 100 foram digitados. 

numero_1 = int(input("Insira o primeiro valor: "))
numero_2 = int(input("Insira o segundo valor: "))
numero_3 = int(input("Insira o terceiro valor: "))
numero_4 = int(input("Insira o quarto valor: "))
numero_5 = int(input("Insira o quinto valor: "))

i = 0

if numero_1 > 100:
	i += 1

if numero_2 > 100:
	i += 1

if numero_3 > 100:
	i += 1


if numero_4 > 100:
	i += 1

if numero_5 > 100:
	i += 1

print(f"Há {i} números maiores que 100.")




