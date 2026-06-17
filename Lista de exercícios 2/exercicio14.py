# Faça um algoritmo que receba três notas, calcule e mostre a média e o conceito 
# que segue a tabela abaixo: 
# Média 
# 8,0 |⎯| 10,0 A 

# 7,0 |⎯ 8,0 B 

# 6,0 |⎯ 7,0 C 
 
# 5,0 |⎯ 6,0 D

# 0,0 |⎯ 5,0 E


nota_1 = int(input("Insira uma das notas médias dos 3 bimestres: "))
nota_2 = int(input("Insira uma das notas médias dos 3 bimestres: "))
nota_3 = int(input("Insira uma das notas médias dos 3 bimestres: "))

soma_notas = nota_1 + nota_2 + nota_3
media_notas = soma_notas / 3

if media_notas > 8:
	print("Parabéns!\n", "Sua nota: A")
elif media_notas > 7 and media_notas <= 8:
	print("Parabéns!\n", "Sua nota: B")
elif media_notas > 6 and media_notas <= 7:
	print("Parabéns!\n", "Sua nota: C")
elif media_notas > 5 and media_notas <= 6:
   print("Estude mais da próxima vez!\n", "Sua nota: D")
elif media_notas >= 0 and media_notas <= 5:
   print("Estude mais da próxima vez!\n", "Sua nota: E")

