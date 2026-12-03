from solucao import two_sum


def verificar(numeros, alvo):
    resultado = two_sum(numeros, alvo)
    assert resultado is not None
    i, j = resultado
    assert i < j
    assert numeros[i] + numeros[j] == alvo


def test_exemplos():
    verificar([2, 7, 11, 15], 9)
    verificar([3, 2, 4], 6)


def test_repetidos():
    verificar([3, 3], 6)


def test_negativos():
    verificar([-1, -2, -3, -4, -5], -8)


def test_sem_resposta():
    assert two_sum([1, 2, 3], 10) is None
    assert two_sum([], 1) is None


def test_nao_reusa_o_mesmo_elemento():
    assert two_sum([5], 10) is None


def test_lista_grande():
    numeros = list(range(100_000))
    verificar(numeros, 99_998 + 99_999)
