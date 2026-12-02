LABORATORIO TEMA 7

DATOS GENERALES
Estudiante: ANGEL DANIEL TAPIA FERNANDEZ
Tema: Git, refactorización, TDD y principios SOLID
Lenguaje: Python
Editor: Visual Studio Code
Control de versiones: Git y GitHub

DESCRIPCIÓN
Este repositorio contiene el desarrollo del Laboratorio Tema 7. El propósito del proyecto es aplicar control de versiones con Git y GitHub, refactorización, pruebas unitarias mediante TDD y principios SOLID.

OBJETIVOS
Utilizar Git para registrar el historial de cambios.
Trabajar con ramas y fusionarlas con la rama principal.
Refactorizar un programa de cálculo de áreas.
Desarrollar una función mediante TDD.
Aplicar los principios SRP y Open/Closed de SOLID.
Ejecutar pruebas unitarias con pytest.

ESTRUCTURA DEL PROYECTO
figuras_original.py: versión inicial del programa de áreas.
figuras_refactorizado.py: versión mejorada y modular.
numero_primo.py: función para determinar si un número es primo.
test_numero_primo.py: pruebas unitarias de la función.
figuras_solid.py: aplicación de SRP y Open/Closed.
.gitignore: archivos y carpetas que Git debe ignorar.

REFACTORIZACIÓN

La versión inicial del programa de figuras utilizaba nombres de variables poco descriptivos y concentraba la lectura de datos, el cálculo y la presentación en un mismo bloque.

La versión refactorizada incorpora:

Funciones independientes para cada figura.
Nombres de variables descriptivos.
Validación de dimensiones.
Uso de math.pi.
Separación entre entrada, cálculo y presentación.
Manejo de errores con try y except.

DESARROLLO GUIADO POR PRUEBAS
La función es_primo se desarrolló siguiendo el ciclo TDD:

RED
Primero se escribieron las pruebas sin implementar la función. La ejecución falló porque es_primo todavía no existía.

GREEN
Se implementó una solución mínima para conseguir que las tres pruebas iniciales pasaran correctamente.

REFACTOR
Se optimizó el algoritmo utilizando isqrt, descartando números pares y comprobando solamente divisores impares hasta la raíz cuadrada. Después de la mejora, las seis pruebas continuaron pasando.

PRINCIPIOS SOLID

Responsabilidad única
Cada clase tiene una responsabilidad específica. Las clases Circulo, Rectangulo, Triangulo y Cuadrado calculan sus respectivas áreas, mientras que PresentadorDeArea muestra los resultados.

Open/Closed
El programa está abierto a extensiones y cerrado a modificaciones. La clase Cuadrado se añadió sin modificar las clases existentes ni el presentador.

INSTALACIÓN DE PYTEST
python -m pip install pytest

EJECUCIÓN DE LAS PRUEBAS
python -m pytest -v
Resultado esperado:

6 passed

EJECUCIÓN DE LOS PROGRAMAS

Programa original:

python figuras_original.py
Programa refactorizado:

python figuras_refactorizado.py
Ejemplo de principios SOLID:

python figuras_solid.py

CONCLUSIONES
1.Git y GitHub permitieron registrar y respaldar las diferentes etapas del proyecto.
2.La refactorización mejoró la legibilidad, modularidad y mantenibilidad del código.
3.TDD permitió desarrollar la función de números primos de forma progresiva y verificable.
4.Los principios SRP y Open/Closed facilitaron la organización y extensión del programa.
