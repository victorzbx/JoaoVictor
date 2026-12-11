print("CÁLCULO DAS FIGURAS GEOMÉTRICAS")
print ("""
1. Circulo
2. Triangulo
3. Retangulo
""")
escolha = input("Digite qual figura deseja calcular: ")

if escolha == "1":
    def calcular_area_circulo():
        raio = float(input("Insira o raio: "))
        return 3.14 * (raio**2)
    print(f"A área do círculo é a seguinte: {calcular_area_circulo()}")

elif escolha == "2":
    def calcular_area_triangulo():
        altura = float(input("Insira  altura: "))
        base =float(input("Insira a base: "))
        return((base*altura)/2)
    print(f"A área do triângulo é a seguinte: {calcular_area_triangulo()}")

elif escolha == "3":
    def calcular_area_retangula():
        altura = float(input("Insira a altura: "))
        base = float(input("Insira a base: "))
        return(base*altura)
    print(f"A área do retângulo é a seguinte: {calcular_area_retangula()}")