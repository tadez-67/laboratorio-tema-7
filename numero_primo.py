from math import isqrt


def es_primo(numero: int) -> bool:
    """Determina si un número entero es primo."""

    if not isinstance(numero, int):
        raise TypeError("El valor debe ser un número entero.")

    if numero < 2:
        return False

    if numero == 2:
        return True

    if numero % 2 == 0:
        return False

    limite = isqrt(numero)

    for divisor in range(3, limite + 1, 2):
        if numero % divisor == 0:
            return False

    return True