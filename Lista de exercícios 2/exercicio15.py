# Faça um algoritmo que receba três notas de um aluno, calcule e mostre a média 
# aritmética e a mensagem que segue a tabela abaixo. Para alunos de exame, 
# calcule e mostre a nota mínima a ser tirada no exame para que o aluno obtenha 
# aprovação, considerando que a média no exame é 6,0. 

# Média

# 0,0 |⎯ 3,0 
# Reprovado 

# 3,0 |⎯ 7,0 
# Exame

# 7,0 |⎯| 10,0 
# Aprovado

print("Insira as notas de cada bimestre conforme dito nas mensagens.")

nota_1 = int(input("Insira a nota média do primeiro bimestre: "))
nota_2 = int(input("Insira a nota média do segundo bimestre: "))
nota_3 = int(input("Insira a nota média do terceiro bimestre: "))

soma_notas = nota_1 + nota_2 + nota_3
media_notas = soma_notas / 3
nota_necessaria = 6 - media_notas

if media_notas > 7 and media_notas <= 10:
	print("Parabéns, você foi APROVADO!")
elif media_notas > 3 and media_notas <= 7:
	print("Você está de EXAME.\n", "Sua média:", media_notas, "\nNota necessária:", nota_necessaria)
elif media_notas >= 0 and media_notas <= 3:
	print("Você está REPROVADO. Estude mais da próxima vez. Com muito esforço se alcança alturas inimagináveis.")