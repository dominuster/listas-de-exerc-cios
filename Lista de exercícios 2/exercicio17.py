# 17. Fazer um algoritmo, que considerando três valores informados pelo usuário, 
# mostrar se eles correspondem ou não aos comprimentos dos lados de um 
# triângulo.  Em caso positivo, mostrar se é um triângulo eqüilátero, isósceles ou 
# escaleno.   
# Obs:  - O comprimento de cada lado de um triângulo é menor do que a soma dos 
# comprimentos dos outros dois lados.
#  - Triângulo Eqüilátero: tem os comprimentos dos três lados iguais.
#  - Triângulo Isósceles – tem os comprimentos de dois lados iguais.
#  - Triângulo Escaleno – tem os comprimentos de seus três lados diferentes.

print("Informe três valores, tendo em vista que serão utilizados para definir um tipo de triângulo.")
fValue = int(input("Primeiro valor: "))
sValue = int(input("Segundo valor: "))
tValue = int(input("Terceiro valor: "))

if sValue + tValue > fValue or tValue + fValue > sValue or fValue + sValue > tValue:
	if fValue == sValue == tValue:
		print("O seu triângulo é equilátero.")
	elif fValue != sValue == tValue or fValue == sValue != tValue or sValue != fValue == tValue:
		print("O seu triângulo é isóceles.")
	elif fValue != sValue != tValue:
		print("O seu triângulo é de escaleno.")
else:
	print("Os seus valores não formam um triângulo.")
