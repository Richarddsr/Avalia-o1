""" 4. (3.0 pontos) Crie um programa para analisar vendas de produtos.
O programa deve ter uma função chamada analisar_vendas que receba uma lista
com os valores de vendas.
A função deve retornar:
● O total de vendedores.
● O valor da maior venda.
● O valor da menor venda.
● A quantidade de vendedores com vendas acima de R$ 5.000,00.
● A média de vendas. O programa deve:
● Ler os valores de vendas até o usuário digitar -1.
● Chamar a função e exibir os resultados.
Exemplo de interação:
Digite o valor da venda: 3200
Digite o valor da venda: 7500
Digite o valor da venda: 1800
Digite o valor da venda: 5600
Digite o valor da venda: -1
Resultados:
Total de vendedores: 4
Maior venda: R$ 7500.00
Menor venda: R$ 1800.00
Quantidade de vendedores com venda acima de R$ 5000: 2
Média de vendas: R$ 4525.00.
Universidade Federal de Santa Catarina
Obs.: Utilizar funções e listas com processamento. """


vendedores = 0
vendas = []
def analisar_vendas():
    global media, vendedores
    while True:
        venda = float(input("Digite o valor da venda, ou digite -1 para encerrar: "))
        vendas.append(venda)
        if venda == -1:
            print("Encerrando programa")
            break
        elif venda >= 5000:
            vendedores += 1

    media = sum(vendas) / len(vendas)
    print("\n Resultados na Universidade Federal de Santa Catarina")
    print(f"Média de vendas: {media}. ")
    print(f"A maior venda foi de {max(vendas)}!")
    print(f"A menor venda foi de {min(vendas)}!")
    print(f"Quantidade de vendedores com venda acimda de R$ 5000: {vendedores}")






if __name__ == "__main__":
    analisar_vendas()