""" (2.0 pontos) Desenvolva um programa que permita cadastrar as notas de alunos
em uma disciplina. - Ler o nome e a nota de cada aluno. - Armazenar somente as
notas em uma lista. - O cadastro deve ser encerrado quando for digitada uma nota
negativa.
Ao final, o programa deve calcular e exibir:
Universidade Federal de Santa Catarina
● A quantidade total de alunos cadastrados.
● A maior nota registrada.
● A menor nota registrada.
● A média geral da turma.
Exemplo de interação:
Digite o nome do aluno: Ana
Digite a nota: 8.5
Digite o nome do aluno: Lucas
Digite a nota: 6.0
Digite o nome do aluno: Marina
Digite a nota: 9.2
Digite o nome do aluno: Fim
Digite a nota: -1
Quantidade de alunos: 3
Maior nota: 9.2
Menor nota: 6.0
Média da turma: 7.90 .
Obs.: Utilizar listas e análise de dados. """

notas = []
alunos = []
while True:
    nome = input("Digite seu nome: ")
    alunos.append(nome)
    nota = float(input(f"Digite sua nota, {nome}, ou -1 para encerrar o programa:  "))
    notas.append(nota)
    if nota <= -1:
        print("Encerrando programa")
        break
media = sum(notas) / len(alunos)
print("\n")
print(f"A média de notas da turma é: {media}! ")
print(f"A menor nota é {min(notas)}! ")
print(f"A maior nota é: {max(notas)}! ")
print(f"Houve um total de {len(alunos)} alunos matriculados na Universidade Federal de Santa Catarina! ")


# a menor nota ficou como "-1" porque a questão pediu que fosse assim, caso contrarío o erro poderia ser corrigido com outra váriavel, assim:
""" sair = input("Digite 'sair' para encerrar o programa: ")
if sair.lower() == sair:
    print("encerrando programa..")
    break """
