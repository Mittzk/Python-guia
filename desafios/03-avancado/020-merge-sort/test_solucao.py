import random

from solucao import merge_sort


def test_basico():
    assert merge_sort([5, 2, 9, 1]) == [1, 2, 5, 9]


def test_vazia_e_um_elemento():
    assert merge_sort([]) == []
    assert merge_sort([1]) == [1]


def test_repetidos_e_negativos():
    assert merge_sort([3, -1, 3, 0, -1]) == [-1, -1, 0, 3, 3]


def test_ja_ordenada_e_inversa():
    assert merge_sort([1, 2, 3, 4]) == [1, 2, 3, 4]
    assert merge_sort([4, 3, 2, 1]) == [1, 2, 3, 4]


def test_nao_altera_original():
    original = [3, 1, 2]
    resultado = merge_sort(original)
    assert original == [3, 1, 2]
    assert resultado is not original


def test_aleatoria_grande():
    random.seed(42)
    lista = [random.randint(-1000, 1000) for _ in range(5000)]
    assert merge_sort(lista) == sorted(lista)
