def _digito_verificador(digitos: list[int]) -> int:
    peso = len(digitos) + 1
    soma = sum(d * (peso - i) for i, d in enumerate(digitos))
    resto = (soma * 10) % 11
    return 0 if resto == 10 else resto


def validar_cpf(cpf: str) -> bool:
    digitos = [int(c) for c in cpf if c.isdigit()]
    if len(digitos) != 11:
        return False
    if len(set(digitos)) == 1:
        return False
    if any(c.isalpha() for c in cpf):
        return False
    d1 = _digito_verificador(digitos[:9])
    d2 = _digito_verificador(digitos[:9] + [d1])
    return digitos[9] == d1 and digitos[10] == d2
