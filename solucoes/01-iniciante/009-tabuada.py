def tabuada(n: int, ate: int = 10) -> list[str]:
    return [f"{n} x {i} = {n * i}" for i in range(1, ate + 1)]
