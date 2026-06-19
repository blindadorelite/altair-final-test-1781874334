"""math_utils.py — Funciones matemáticas puras.

Este módulo proporciona tres funciones matemáticas fundamentales:
- factorial: cálculo del factorial de un número entero no negativo.
- is_prime: verificación de primalidad para enteros >= 2.
- fib: cálculo del n-ésimo número de Fibonacci (indexado desde 0).
"""

from typing import Union


def factorial(n: int) -> int:
    """Calcula el factorial de un número entero no negativo.

    Args:
        n: Número entero >= 0.

    Returns:
        El factorial de n (n!).

    Raises:
        ValueError: Si n < 0 o si n no es de tipo entero.
    """
    if not isinstance(n, int):
        raise ValueError(f"n debe ser entero, se recibió {type(n).__name__}")
    if n < 0:
        raise ValueError(f"n debe ser >= 0, se recibió {n}")

    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def is_prime(n: int) -> bool:
    """Determina si un número entero >= 2 es primo.

    Args:
        n: Número entero >= 2.

    Returns:
        True si n es primo, False en caso contrario.

    Raises:
        ValueError: Si n < 2 o si n no es de tipo entero.
    """
    if not isinstance(n, int):
        raise ValueError(f"n debe ser entero, se recibió {type(n).__name__}")
    if n < 2:
        raise ValueError(f"n debe ser >= 2, se recibió {n}")

    if n == 2:
        return True
    if n % 2 == 0:
        return False

    # Solo probamos divisores impares hasta sqrt(n)
    limite = int(n ** 0.5)
    for divisor in range(3, limite + 1, 2):
        if n % divisor == 0:
            return False
    return True


def fib(n: int) -> int:
    """Calcula el n-ésimo número de Fibonacci (indexado desde 0).

    Definición:
        fib(0) = 0
        fib(1) = 1
        fib(n) = fib(n-1) + fib(n-2) para n > 1

    Args:
        n: Índice entero >= 0.

    Returns:
        El n-ésimo número de Fibonacci.

    Raises:
        ValueError: Si n < 0 o si n no es de tipo entero.
    """
    if not isinstance(n, int):
        raise ValueError(f"n debe ser entero, se recibió {type(n).__name__}")
    if n < 0:
        raise ValueError(f"n debe ser >= 0, se recibió {n}")

    if n == 0:
        return 0
    if n == 1:
        return 1

    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


if __name__ == "__main__":
    # Demostración de las funciones
    print(f"factorial(6) = {factorial(6)}")           # 720
    print(f"is_prime(7)  = {is_prime(7)}")            # True
    print(f"is_prime(10) = {is_prime(10)}")           # False
    print(f"fib(10)      = {fib(10)}")                # 55
