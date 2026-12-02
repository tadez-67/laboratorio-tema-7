import math


def validar_dimension(valor: float, nombre: str) -> None:
    if valor <= 0:
        raise ValueError(f"{nombre} debe ser mayor que cero.")


def calcular_area_circulo(radio: float) -> float:
    validar_dimension(radio, "El radio")
    return math.pi * radio ** 2


def calcular_area_rectangulo(base: float, altura: float) -> float:
    validar_dimension(base, "La base")
    validar_dimension(altura, "La altura")
    return base * altura


def calcular_area_triangulo(base: float, altura: float) -> float:
    validar_dimension(base, "La base")
    validar_dimension(altura, "La altura")
    return base * altura / 2


def solicitar_numero(mensaje: str) -> float:
    return float(input(mensaje))


def ejecutar_programa() -> None:
    figura = input(
        "Ingrese una figura: circulo, rectangulo o triangulo: "
    ).strip().lower()

    try:
        if figura == "circulo":
            radio = solicitar_numero("Ingrese el radio: ")
            area = calcular_area_circulo(radio)

        elif figura == "rectangulo":
            base = solicitar_numero("Ingrese la base: ")
            altura = solicitar_numero("Ingrese la altura: ")
            area = calcular_area_rectangulo(base, altura)

        elif figura == "triangulo":
            base = solicitar_numero("Ingrese la base: ")
            altura = solicitar_numero("Ingrese la altura: ")
            area = calcular_area_triangulo(base, altura)

        else:
            print("La figura ingresada no está disponible.")
            return

        print(f"El área del {figura} es: {area:.2f}")

    except ValueError as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    ejecutar_programa()