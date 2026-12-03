from solucao import contar_vogais


def test_basico():
    assert contar_vogais("python") == 1
    assert contar_vogais("Banana") == 3


def test_sem_vogais():
    assert contar_vogais("rhythm") == 0
    assert contar_vogais("") == 0


def test_maiusculas():
    assert contar_vogais("AEIOU") == 5


def test_acentos():
    assert contar_vogais("áéíóú") == 5
    assert contar_vogais("Olá, você") == 4
