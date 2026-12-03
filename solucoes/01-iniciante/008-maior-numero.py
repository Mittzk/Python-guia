def maior_numero(numeros: list[float]) -> float:
    if not numeros:
        raise ValueError("lista vazia")
    maior = numeros[0]
    for n in numeros[1:]:
        if n > maior:
            maior = n
    return maior
