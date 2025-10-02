""" 1. (2.0 pontos) Crie um programa que possua uma função chamada avaliar_idade
que receba dois parâmetros: nome (texto) e idade (inteiro). A função deve retornar
uma mensagem conforme as faixas de idade: - Até 12 anos: "nome é uma
criança." - De 13 a 17 anos: "nome é um adolescente." - De 18 a 59 anos: "nome é
um adulto." - 60 anos ou mais: "nome é um idoso." No programa principal, solicite
o nome e idade de várias pessoas e mostre a avaliação. O programa deve
continuar até o usuário informar 'fim' como nome.
Exemplo de interação:
Nome: Ana
Idade: 10
Resultado: Ana é uma criança.
Nome: Lucas
Idade: 65
Resultado: Lucas é um idoso.
Nome: fim
Programa encerrado.
Obs.: Utilizar função e estruturas de decisão.
 """
def avaliar_idade():
    while True:
        nome = input("Digite seu nome, ou 'fim' para encerrar o programa: ")
        idade = int(input("Digite sua idade: "))
        if nome.lower() == "fim":
            print("Encerrando programa.")
            break
        if idade <= 12:
            print(f"{nome}, voce ainda é uma criança!")
        elif idade >= 13 and idade <= 17:
            print(f"{nome}, é um adolescente")
        elif idade >= 18 and idade <= 59:
            print(f"{nome}, é um adulto")
        elif idade >= 60:
            print(f"{nome}, é um idoso")
        else:
            print(f"{nome}, idade inválida!")
        

        
        
        


if __name__ == "__main__":
    avaliar_idade()