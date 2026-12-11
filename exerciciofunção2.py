
def encontra_maior():
    lista = []
    for n in range(10):
        numero = int(input("Digite o numero que deseja adicionar: "))
        lista.append(numero)
    print(f"A lista de números é: {lista}")
    maior_num = max(lista)
    print(f"O maior número da lista é: {maior_num}")
    return maior_num
    