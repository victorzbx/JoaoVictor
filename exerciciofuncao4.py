lista = []
for i in range(10):
    num = int(input("Digite o número que deseja adicionar: "))
    lista.append(num)

def lista_inteiros(lista):
    num_pares = []
    for num in lista:
        if num % 2 == 0:
            num_pares.append(num)
    return num_pares
print(f"A lista de números pares é a seguinte: {lista_inteiros(lista)}")