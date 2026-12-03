import pytest
from solucao import fatorial


def test_casos_base():
    assert fatorial(0) == 1
    assert fatorial(1) == 1


def test_valores():
    assert fatorial(5) == 120
    assert fatorial(10) == 3628800


def test_grande():
    assert fatorial(20) == 2432902008176640000


def test_negativo():
    with pytest.raises(ValueError):
        fatorial(-1)
