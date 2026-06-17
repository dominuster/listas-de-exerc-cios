# 1 - Crie duas listas vazias: nomes e medias. Escreva um programa que peça ao usuário 
# para digitar o nome de 5 alunos e a média final de cada um. Guarde os nomes na 
# primeira lista e as médias na segunda lista. 
# Cálculos exigidos: Após o cadastro, o programa deve percorrer as listas e calcular a 
# média geral da turma. 
# Saída: Imprima o nome de cada aluno ao lado de sua nota e, ao final, informe quantos 
# alunos ficaram acima da média geral da turma. 

nomes_alunos = []
media_alunos = []
soma_total = 0
alunos_acima_media = []
medias_dos_alunos_acima = []
contador_acima_media = 0

for i in range(5):
    nome_inserido = input(f"Insira o nome do {i + 1}º aluno: ")
    nomes_alunos.append(nome_inserido)
    media_inserida = float(input(f"Insira a média do {i + 1}º aluno: \n"))
    media_alunos.append(media_inserida)
    soma_total += media_inserida

media_geral = soma_total / 5

for i in range(5):
    if media_alunos[i] > media_geral:
        medias_dos_alunos_acima.append(media_alunos[i])
        alunos_acima_media.append(nomes_alunos[i])
        contador_acima_media += 1

tamanho = len(alunos_acima_media)

print(f"Média geral: {media_geral}.")
print(f"Médias dos alunos")
for i in range(5):
    print(f"{nomes_alunos[i]} ({media_alunos[i]})")
    

if contador_acima_media != 0:
    print("Alunos que estão acima da média: ")
    for i in range(tamanho):
        print(f"{alunos_acima_media[i]}, ({medias_dos_alunos_acima[i]})")


