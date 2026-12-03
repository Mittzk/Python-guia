import pytest
from solucao import fibonacci


def test_casos_pequenos():
    assert fibonacci(0) == []
    assert fibonacci(1) == [0]
    assert fibonacci(2) == [0, 1]


def test_dez():
    assert fibonacci(10) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]


def test_recorrencia_para_n_grande():
    seq = fibonacci(90)
    assert len(seq) == 90
    for i in range(2, 90):
        assert seq[i] == seq[i - 1] + seq[i - 2]


def test_negativo():
    with pytest.raises(ValueError):
        fibonacci(-1)
