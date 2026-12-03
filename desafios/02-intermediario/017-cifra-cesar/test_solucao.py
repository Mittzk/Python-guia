from solucao import cifra_cesar


def test_basico():
    assert cifra_cesar("abc", 3) == "def"


def test_volta_no_alfabeto():
    assert cifra_cesar("xyz", 3) == "abc"


def test_maiusculas_e_pontuacao():
    assert cifra_cesar("Python!", 1) == "Qzuipo!"


def test_negativo():
    assert cifra_cesar("def", -3) == "abc"


def test_deslocamento_maior_que_26():
    assert cifra_cesar("abc", 29) == cifra_cesar("abc", 3)


def test_ida_e_volta():
    texto = "Hello, World 123!"
    assert cifra_cesar(cifra_cesar(texto, 7), -7) == texto


def test_acentos_ficam_iguais():
    assert cifra_cesar("ação", 1) == "bçãp"
