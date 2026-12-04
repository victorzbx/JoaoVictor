# Exercício 1: Resolução
L = [10, 39, 18, 17, 40]

for numero in L:
    if contador == 0:
        maior_numero = (max(L))
        contador += 1
    menor_numero = (min(L))

    media_geometrica = (maior_numero * menor_numero) ** 0.5
print(f"A média geométrica dos dois números é: {media_geometrica:.2f}")