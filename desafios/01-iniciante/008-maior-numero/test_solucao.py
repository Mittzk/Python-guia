import pytest
from solucao import maior_numero


def test_basico():
    assert maior_numero([3, 1, 4, 1, 5, 9, 2, 6]) == 9


def test_negativos():
    assert maior_numero([-5, -2, -9]) == -2


def test_um_elemento():
    assert maior_numero([7]) == 7


def test_floats():
    assert maior_numero([1.5, 2.5, 2.4]) == 2.5


def test_lista_vazia():
    with pytest.raises(ValueError):
        maior_numero([])
