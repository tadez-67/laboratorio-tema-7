tipo = input("Ingrese figura: circulo, rectangulo o triangulo: ")

if tipo == "circulo":
    r = float(input("Radio: "))
    a = 3.1416 * r * r
    print("Área:", a)

elif tipo == "rectangulo":
    b = float(input("Base: "))
    h = float(input("Altura: "))
    a = b * h
    print("Área:", a)

elif tipo == "triangulo":
    b = float(input("Base: "))
    h = float(input("Altura: "))
    a = b * h / 2
    print("Área:", a)

else:
    print("Figura incorrecta")