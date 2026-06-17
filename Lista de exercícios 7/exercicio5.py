# 5 - Uma empresa fez uma pesquisa de satisfação onde as notas possíveis eram apenas 1 
# (Ruim), 2 (Bom) e 3 (Excelente). Crie uma lista longa simulando as respostas de 20 
# clientes (ex: votos = [1, 2, 3, 2, 2, 1, 3, ...]). 
# Cálculos exigidos: Crie uma lógica para contar quantas vezes cada nota aparece na 
# lista. Em seguida, calcule o percentual que cada categoria representa em relação ao total 
# de 20 votos. 
# Saída: Imprima um relatório gerencial informando a quantidade absoluta de votos e a 
# porcentagem para "Ruim", "Bom" e "Excelente". Indique também qual foi a avaliação 
# vencedora (a que teve mais votos).

lista_votos = []
contagem_notas_ruins = 0
contagem_notas_boas = 0
contagem_notas_excelentes = 0

# 20 -> 100
# 5 -> ?

# 20 * porcentagem = 500
# porcentagem = 500 / 20

def calcular_porcentagem(contagem_da_nota):
    porcentagem = (100 * contagem_da_nota) / 20
    return porcentagem


for i in range(20):
    voto = int(input("Insira seu voto (1 - Ruim, 2 - Bom, 3 - Excelente): "))
    if voto == 1:
        contagem_notas_ruins += 1
        lista_votos.append(voto)
    elif voto == 2:
        contagem_notas_boas += 1
        lista_votos.append(voto)
    elif voto == 3:
        contagem_notas_excelentes += 1
        lista_votos.append(voto)

print(f"Análise geral de votos:\nRuim - {contagem_notas_ruins} ({calcular_porcentagem(contagem_notas_ruins)}%)")
print(f"Bom - {contagem_notas_boas} ({calcular_porcentagem(contagem_notas_boas)}%)")
print(f"Excelente - {contagem_notas_excelentes} ({calcular_porcentagem(contagem_notas_excelentes)}%)")
        

    
        
