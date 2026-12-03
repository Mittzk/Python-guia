from solucao import soma_digitos


def test_simples():
    assert soma_digitos(123) == 6
    assert soma_digitos(0) == 0
    assert soma_digitos(7) == 7


def test_grande():
    assert soma_digitos(9999) == 36
    assert soma_digitos(1000000) == 1


def test_negativo():
    assert soma_digitos(-45) == 9
