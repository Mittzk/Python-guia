from solucao import tabuada


def test_padrao():
    resultado = tabuada(2)
    assert len(resultado) == 10
    assert resultado[0] == "2 x 1 = 2"
    assert resultado[-1] == "2 x 10 = 20"


def test_ate_customizado():
    assert tabuada(5, ate=3) == ["5 x 1 = 5", "5 x 2 = 10", "5 x 3 = 15"]


def test_zero():
    assert tabuada(0, ate=2) == ["0 x 1 = 0", "0 x 2 = 0"]
