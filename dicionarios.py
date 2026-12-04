agenda = {}
while True:
    cpf = input("Digite o seu CPF: ")
    nome = input("Digite o seu nome: ") 
    idade = input("Digite a sua idade: ")
    telefone = input("Digite o seu telefone: ")
    agenda[cpf] = {
        'nome': nome,
        'idade': idade,
        'telefone': telefone
    }
    deseja_parar = input("Deseja encerrar o programa? : ").upper()
    if deseja_parar == "SIM":
        break

print(f"A agenda é a seguinte: {agenda['nome']}, {agenda['idade']}, {agenda['telefone']}")