""" 3. (3.0 pontos) Crie um programa que leia os tempos (em minutos) que 10 atletas
levaram para completar uma prova.
● Armazenar os tempos em uma lista.
● Calcular e mostrar:
● O melhor tempo (menor valor).
● O pior tempo (maior valor).
● A média dos tempos.
Exemplo de interação:
Universidade Federal de Santa Catarina
Digite o tempo do atleta 1: 12.5
Digite o tempo do atleta 2: 13.2 ...
Digite o tempo do atleta 10: 11.8
Melhor tempo: 11.8 minutos
Pior tempo: 14.7 minutos
Tempo médio: 12.94 minutos.
Obs.: Utilizar listas e cálculo de estatísticas. """

atletas = []
while True:
    tempo = float(input("Digite o tempo do atleta em minutos: "))
    print(f"Atleta completou a prova em {tempo} minutos!")
    atletas.append(tempo)
    sair = input("Digite 'sair' para encerrar o programa, ou qualquer tecla para continuar: ")
    if sair.lower() == "sair":
        print("Programa encerrado! Segue o relatorio abaixo: \n")
        break
media = sum(atletas) / len(atletas)
print("Universidade Federal de Santa catarina")
print(f"O tempo medio foi de: {media}")
print(f"O pior valor foi de: {min(atletas)}")
print(f"o melhor valor foi de: {max(atletas)}")


