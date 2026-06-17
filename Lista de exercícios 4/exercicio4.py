# 4. Faça um procedimento que recebe por parâmetro os valores necessários para o 
# cálculo da fórmula de báskara e imprima as suas raízes, caso seja possível calcular. 

def bhaskara(a, b, c):
	delta = (b ** 2) - 4*a*c
	delta = delta ** (1/2)
	x1 = (-b + delta) / 2
	x2 = (-b - delta) / 2
	dic = {"x1" : x1 , "x2" : x2}
	return dic

equacao = bhaskara(1, 4, -53)

print("Valor de x1 = ", equacao["x1"])
print("Valor de x2 = ", equacao["x2"])


		
