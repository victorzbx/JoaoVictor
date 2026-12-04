dados = {}
dados_backup = {}
while True:
    chave = input("Digite a chave: ")
    valor = input("Digite o valor da chave: ")

    dados[chave] = valor
    dados_backup[chave] = valor

    if len(dados) == 5:
        print(f"O dicionário é: {dados}")
        dados.clear()

    deseja_parar = input("Deseja encerrar o programa? : ").upper()
    if deseja_parar == "SIM":
        break