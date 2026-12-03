def contar_vogais(texto: str) -> int:
    vogais = "aeiouáéíóúâêôãõà"
    return sum(1 for c in texto.lower() if c in vogais)
