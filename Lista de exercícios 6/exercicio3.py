# 3. Uma escola deseja saber se existem alunos cursando, simultaneamente, as disciplinas 
# Lógica e Linguagem de Programação. Coloque os números das matrículas dos alunos 
# que cursam Lógica em uma lista, no máximo 10 alunos. Coloque os números das 
# matrículas dos alunos que cursam Linguagem de Programação em outra lista, no 
# máximo 8 alunos. Mostre o número de matrícula que aparece nas duas listas.

# Variáveis base
qntd_máxima_logica = 0
qntd_máxima_linguagem = 0
i = 1
alunos_logica = []
alunos_linguagem = []

# Estrutura de repetição
while True:
    matricula_aluno = int(input(f"Insira a {i}ª matrícula (insira 0 para parar): "))
    i += 1
    curso_aluno = input("Insira seu curso (lógica ou linguagem de programação):")
    if matricula_aluno == 0:
        print("Fechando programa...")
        break

    if curso_aluno == "lógica":
        alunos_logica.append(matricula_aluno)
        qntd_máxima_logica += 1
    elif curso_aluno == "linguagem de programação":
        alunos_linguagem.append(matricula_aluno)
        qntd_máxima_linguagem += 1

    if qntd_máxima_logica == 10:
        print(f"Quantidade máxima de alunos em Lógica atingida ({qntd_máxima_logica})!")
    elif qntd_máxima_logica == 11:
        qntd_máxima_logica -= 1
        print(f"Quantidade máxima de alunos em Lógica atingida ({qntd_máxima_logica})!")
        alunos_logica.pop()

    if qntd_máxima_linguagem == 8:
        print(f"Quantidade máxima de alunos em Linguagem de Programação atingida ({qntd_máxima_linguagem})!")
    elif qntd_máxima_linguagem == 9:
        print(f"Quantidade máxima de alunos em Linguagem de Programação atingida ({qntd_máxima_linguagem})!")
        qntd_máxima_linguagem -= 1
        alunos_linguagem.pop()
    

print(f"Alunos que estão matriculados nas aulas de Lógica: {alunos_logica}\nAlunos que estão matriculados em Linguagem de programação: {alunos_linguagem}")
    

