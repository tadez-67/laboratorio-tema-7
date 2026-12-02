from abc import ABC, abstractmethod
from dataclasses import dataclass
import math


class Figura(ABC):
    @abstractmethod
    def calcular_area(self) -> float:
        """Calcula y devuelve el área de la figura."""
        pass


@dataclass
class Circulo(Figura):
    radio: float

    def calcular_area(self) -> float:
        if self.radio <= 0:
            raise ValueError("El radio debe ser mayor que cero.")

        return math.pi * self.radio ** 2


@dataclass
class Rectangulo(Figura):
    base: float
    altura: float

    def calcular_area(self) -> float:
        if self.base <= 0 or self.altura <= 0:
            raise ValueError(
                "La base y la altura deben ser mayores que cero."
            )

        return self.base * self.altura


@dataclass
class Triangulo(Figura):
    base: float
    altura: float

    def calcular_area(self) -> float:
        if self.base <= 0 or self.altura <= 0:
            raise ValueError(
                "La base y la altura deben ser mayores que cero."
            )

        return self.base * self.altura / 2


@dataclass
class Cuadrado(Figura):
    lado: float

    def calcular_area(self) -> float:
        if self.lado <= 0:
            raise ValueError("El lado debe ser mayor que cero.")

        return self.lado ** 2


class PresentadorDeArea:
    @staticmethod
    def mostrar(figura: Figura) -> None:
        nombre = figura.__class__.__name__
        area = figura.calcular_area()
        print(f"Área de {nombre}: {area:.2f}")


def ejecutar_demostracion() -> None:
    figuras = [
        Circulo(5),
        Rectangulo(10, 4),
        Triangulo(8, 6),
        Cuadrado(7),
    ]

    for figura in figuras:
        PresentadorDeArea.mostrar(figura)


if __name__ == "__main__":
    ejecutar_demostracion()