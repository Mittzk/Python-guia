from solucao import primos_ate


def test_sem_primos():
    assert primos_ate(0) == []
    assert primos_ate(1) == []


def test_primeiros():
    assert primos_ate(2) == [2]
    assert primos_ate(20) == [2, 3, 5, 7, 11, 13, 17, 19]


def test_quantidade_ate_100():
    assert len(primos_ate(100)) == 25


def test_quantidade_ate_10000():
    assert len(primos_ate(10_000)) == 1229
