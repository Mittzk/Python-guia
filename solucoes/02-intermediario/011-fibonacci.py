def fibonacci(n: int) -> list[int]:
    if n < 0:
        raise ValueError("n não pode ser negativo")
    sequencia = []
    a, b = 0, 1
    for _ in range(n):
        sequencia.append(a)
        a, b = b, a + b
    return sequencia
