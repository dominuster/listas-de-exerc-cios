# 16. Fazer um algoritmo para ajudar a bilheteria do metrô.  O operador deve informar 
# o tipo do bilhete (unitário, duplo ou 10 viagens) e o valor pago pelo passageiro.  
# O sistema deve mostrar, então, a quantidade de bilhetes possíveis e o troco que o 
# passageiro deve receber. 
# Considere a seguinte tabela de preço: 
# Bilhete unitário  ..................................... 1,30 

# Bilhete duplo  ........................................ 2,60

# Bilhete de 10 viagens  ......................... 12,00

tipo_ticket= input("Insira o tipo de bilhete que você gostaria: \n" + "- Unitário\n" + "- Duplo\n" + "- 10 viagens ")

# match ticket_type:
# 	case "Unitário":
# 		y_n = input("O valor a ser pago será R$ 1,30. Gostaria de prosseguir? ")
# 		if y_n == "Sim":
# 			price_paid_u = float(input("Por favor, insira o valor que você irá pagar: "))
# 			if price_paid_u < 1.30:
# 				print("Valor insuficiente.")
# 			elif price_paid_u >= 2.60:
# 				print("Com essa quantia, você pode comprar mais passagens.")
# 				print("Seu troco:" , price_paid_u - 1.30)
# 			elif price_paid_u >= 1.30 and price_paid_u < 2.60:
# 				print("Seu troco:" , price_paid_u - 1.30)
# 		else:
# 			print("Fechando programa....")

# 	case "Duplo":
# 		y_n = input("O valor a ser pago será R$ 2,60. Gostaria de prosseguir? ")
# 		if y_n == "Sim":
# 			price_paid_d = float(input("Por favor, insira o valor que você irá pagar: "))
# 			if price_paid_d < 2.60:
# 				print("Valor insuficiente.")
# 			elif price_paid_d >= 12:
# 				print("Com essa quantia, você pode comprar duas passagens, ou até mais. Se precisar, pode voltar e comprar dois bilhetes!")
# 				print("Seu troco:" , price_paid_d - 2.60)
# 			elif price_paid_d >= 2.60 and price_paid_d < 12.00:
# 				print("Seu troco:" , price_paid_d - 2.60)
# 		else:
# 			print("Fechando programa....")

# 	case "10 viagens":
# 		y_n = input("O valor a ser pago será R$ 12,00. Gostaria de prosseguir? ")
# 		if y_n == "Sim":
# 			price_paid_10 = float(input("Por favor, insira o valor que você irá pagar: "))
# 			if price_paid_10 < 12:
# 				print("Valor insuficiente.")
# 			else:
# 				print("Seu troco:" , price_paid_10 - 12)
# 		else:
# 			print("Fechando programa....")

# 	case _:
# 		print("Por favor, insira uma opção válida.")

if tipo_ticket == "Unitário":
    print("Ticket unitário - R$1.30")
    valor_pago = float(input("Insira o valor a ser pago: "))
    
    if valor_pago < 1.30:
        print("Valor insuficiente!") 
    elif 1.30 >= valor_pago < 2.60: #Bilhete unitário
        print(f"Compra efetuada! Seu troco: {valor_pago - 1.30}.") 
    elif 2.60 >= valor_pago < 12: #Bilhete Duplo
        pergunta_prosseguir = input("Com esse valor, é possível comprar outro tipo de passagem. Gostaria de comprar mais uma passagem? ")
        if pergunta_prosseguir == "Sim":
            print(f"Compra efetuada! Seu troco: {valor_pago - 2.60}.")
        else:
            print(f"Compra efetuada! Seu troco: {valor_pago - 1.30}.")
    elif valor_pago >= 12: #10 Bilhetes
        pergunta_prosseguir = input("Com esse valor, é possível comprar outro tipo de passagem. Gostaria de comprar essa passagem (Bilhete de 10 viagens)? ")
        if pergunta_prosseguir == "Sim":
            print(f"Compra efetuada! Seu troco: {valor_pago - 12}.")
        else:
            print(f"Compra efetuada! Seu troco: {valor_pago - 1.30}.")
            
if tipo_ticket == "Duplo":
	print("Ticket duplo - R$2.60")
	valor_pago = float(input("Insira o valor a ser pago: "))
      
	if valor_pago < 2.60:
		print("Valor insuficiente!") 
	elif valor_pago >= 2.60 and valor_pago < 12:
		print(f"Compra efetuada! Seu troco: {valor_pago - 2.60}")
	elif valor_pago >= 12: #10 Bilhetes
		pergunta_prosseguir = input("Com esse valor, é possível comprar outro tipo de passagem. Gostaria de comprar essa passagem (Bilhete de 10 viagens)? ")
		if pergunta_prosseguir == "Sim":
			print(f"Compra efetuada! Seu troco: {valor_pago - 12}.")
		else:
			print(f"Compra efetuada! Seu troco: {valor_pago - 2.60}.")
                  
if tipo_ticket == "10 viagens":
	print("Ticket 10 viagens - R$12.00")
	valor_pago = float(input("Insira o valor a ser pago: "))
      
	if valor_pago < 12:
		print("Valor insuficiente!") 
	elif valor_pago >= 12:
		print(f"Compra efetuada! Seu troco: {valor_pago - 12}")
	