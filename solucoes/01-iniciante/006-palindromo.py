def eh_palindromo(texto: str) -> bool:
    limpo = [c.lower() for c in texto if c.isalnum()]
    return limpo == limpo[::-1]
