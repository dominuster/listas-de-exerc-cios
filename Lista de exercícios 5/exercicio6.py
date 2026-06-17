#  Faça uma função que recebe por parâmetro o tempo de duração de 
# uma fábrica expressa em segundos e imprima esse tempo em horas, 
# minutos e segundos.

def conversao_segundos(segundos):
	minutos = segundos // 60
	horas = minutos // 60
	print(f"A fábrica durará {segundos} segundo(s), {minutos} minuto(s) e {horas} hora(s).")

segundos = int(input("Insira quantos segundos você gostaria que fossem convertidos para minutos e horas: "))
retornar_conversao = conversao_segundos(segundos)