def cifra_cesar(texto: str, deslocamento: int) -> str:
    resultado = []
    for c in texto:
        if "a" <= c <= "z":
            base = ord("a")
        elif "A" <= c <= "Z":
            base = ord("A")
        else:
            resultado.append(c)
            continue
        resultado.append(chr((ord(c) - base + deslocamento) % 26 + base))
    return "".join(resultado)
