def two_sum(numeros: list[int], alvo: int) -> tuple[int, int] | None:
    vistos: dict[int, int] = {}
    for j, valor in enumerate(numeros):
        complemento = alvo - valor
        if complemento in vistos:
            return (vistos[complemento], j)
        vistos[valor] = j
    return None
