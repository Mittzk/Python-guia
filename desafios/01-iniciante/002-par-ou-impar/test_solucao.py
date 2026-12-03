from solucao import par_ou_impar


def test_par():
    assert par_ou_impar(4) == "par"
    assert par_ou_impar(0) == "par"


def test_impar():
    assert par_ou_impar(7) == "impar"
    assert par_ou_impar(1) == "impar"


def test_negativos():
    assert par_ou_impar(-2) == "par"
    assert par_ou_impar(-3) == "impar"
