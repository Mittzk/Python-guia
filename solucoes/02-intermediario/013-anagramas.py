from collections import Counter


def sao_anagramas(a: str, b: str) -> bool:
    def normalizar(s: str) -> Counter:
        return Counter(c for c in s.lower() if not c.isspace())

    return normalizar(a) == normalizar(b)
