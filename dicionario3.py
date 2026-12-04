pessoas = {}
menores = {}

quantidade = int(input("Quantas pessoas deseja cadastrar? "))

for i in range(quantidade):
    nome = input("Digite o nome: ")
    idade = int(input("Digite a idade: "))
    cpf = input("Digite o CPF: ")

    pessoas[nome] = {
        "idade": idade,
        "cpf": cpf
    }

for nome in pessoas:
    if pessoas[nome]["idade"] < 18:
        menores[nome] = pessoas[nome]

for nome in menores:
    pessoas.pop(nome)

print("\nPessoas maiores de idade:")
print(pessoas)

print("\nPessoas menores de idade:")
print(menores)
