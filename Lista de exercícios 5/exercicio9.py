# 9. Agora repita o exercício anterior para um número indefinido de 
# pessoas.

def calcular_media(valor_total, qntd_de_pessoas):
    media = valor_total / qntd_de_pessoas
    return

def calcular_maior(salario_1, salario_2):
    if salario_1 > salario_2:
        print("A maior média salarial é de quem tem apenas um filho.")
    else:
        print("A maior média salarial é de quem tem dois filhos.")
    return

# Variáveis bases: salários
salario_2 = 0
salario_0 = 0
salario_1 = 0
salario_total = 0

# Variáveis bases: quantidade de pessoas
qntd_total = 0
qntd_1 = 0
qntd_2 = 0
qntd_0 = 0

while True:
    nome = input("Por favor, insira seu nome: ")
    salario = float(input("Insira seu salário: "))
    filhos = int(input("Insira quantos filhos você tem: "))
    if filhos ==  2:
        salario_2 += salario
        salario_total += salario
        qntd_2 += 1
        qntd_total += 1
    if filhos == 1:
        salario_1 += salario
        salario_total += salario
        qntd_1 += 1
        qntd_total += 1
    if filhos == 0:
        salario_0 += salario
        salario_total += salario
        qntd_0 += 1
        qntd_total += 1
    
    opcao = input("Gostaria de continuar inserindo pessoas (S / N)? ").upper()
    if opcao == "N":
        print("Fechando programa...")
        break

# Variáveis operadoras
media_salarial_0 = calcular_media(salario_0, qntd_0)
media_salarial_1 = calcular_media(salario_1, qntd_1)
media_salarial_2 = calcular_media(salario_2, qntd_2)
media_salarial_geral = calcular_media(salario_total, qntd_total)

print(f"A média salarial das pessoas que possuem 2 filhos é: {media_salarial_2}")
print(f"A média salarial das pessoas que não possuem nenhum filho é: {media_salarial_0}")
print(calcular_maior(media_salarial_1, media_salarial_2))
print(f"A média salarial geral é: {media_salarial_geral}")
