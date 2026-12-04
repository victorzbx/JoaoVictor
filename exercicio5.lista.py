# Uma turma de formandos está vendendo rifas para angariar recursos financeiros para sua cerimônia de formatura. Construa um programa para cadastrar os nomes das pessoas que compraram a rifa. Ao fim, o programa deve sortear o ganhador do prêmio e imprimir o seu nome.
import random
compradores = []
vendas = int(input("Houveram quantas vendas de rifas: "))

for venda in range(vendas):
    comprador = input("Digite o nome do comprador: ")
    compradores.append(comprador)

print(f"O ganhador do sorteio é: {random.choice(compradores)}! Parabéns!")