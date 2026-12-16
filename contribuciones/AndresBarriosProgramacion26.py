"""Reto #06 · Recursividad. Solución elaborada con asistencia de IA."""
from functools import cache


def validar(n):
    if type(n) is not int or n < 0:
        raise ValueError("Se requiere un entero no negativo")


def cuenta_atras(n=100):
    validar(n)
    print(n)
    if n:
        cuenta_atras(n - 1)


def factorial(n):
    validar(n)
    return 1 if n == 0 else n * factorial(n - 1)


@cache
def fibonacci(n):
    """La posición cero corresponde a F(0) = 0. Se reutilizan resultados."""
    validar(n)
    return n if n < 2 else fibonacci(n - 1) + fibonacci(n - 2)


if __name__ == "__main__":
    cuenta_atras()
    print("5! =", factorial(5))
    print("F(10) =", fibonacci(10))
