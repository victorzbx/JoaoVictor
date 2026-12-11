
def soma_imposto(taxa, custo):
    imposto = custo * (taxa / 100)
    preco_final = custo + imposto
    return preco_final

taxa = float(input("Digite a porcentagem do imposto: "))
custo = float(input("Digite o custo do produto: "))

print(f"O valor final do produto é: {soma_imposto(taxa, custo)}")
