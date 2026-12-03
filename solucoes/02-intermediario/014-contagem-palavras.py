import re
from collections import Counter


def contar_palavras(texto: str) -> dict[str, int]:
    return dict(Counter(re.findall(r"\w+", texto.lower())))
