from solucao import contar_palavras


def test_basico():
    assert contar_palavras("Olá, mundo! Olá...") == {"olá": 2, "mundo": 1}


def test_caixa():
    assert contar_palavras("a b a B") == {"a": 2, "b": 2}


def test_vazio():
    assert contar_palavras("") == {}


def test_frase():
    texto = "Para ser ou não ser, eis a questão."
    resultado = contar_palavras(texto)
    assert resultado["ser"] == 2
    assert resultado["questão"] == 1
    assert sum(resultado.values()) == 8
