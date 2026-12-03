def primos_ate(n: int) -> list[int]:
    if n < 2:
        return []
    eh_primo = [True] * (n + 1)
    eh_primo[0] = eh_primo[1] = False
    for i in range(2, int(n ** 0.5) + 1):
        if eh_primo[i]:
            for multiplo in range(i * i, n + 1, i):
                eh_primo[multiplo] = False
    return [i for i, p in enumerate(eh_primo) if p]
