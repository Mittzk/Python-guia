from solucao import LRUCache


def test_get_e_put_basicos():
    cache = LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    assert cache.get("a") == 1
    assert cache.get("b") == 2


def test_chave_inexistente():
    cache = LRUCache(2)
    assert cache.get("x") == -1


def test_remove_menos_recente():
    cache = LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.get("a")  # "b" vira o menos recente
    cache.put("c", 3)
    assert cache.get("b") == -1
    assert cache.get("a") == 1
    assert cache.get("c") == 3


def test_atualizar_valor_renova_uso():
    cache = LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.put("a", 10)  # atualiza e renova "a"
    cache.put("c", 3)   # remove "b"
    assert cache.get("a") == 10
    assert cache.get("b") == -1


def test_capacidade_um():
    cache = LRUCache(1)
    cache.put("a", 1)
    cache.put("b", 2)
    assert cache.get("a") == -1
    assert cache.get("b") == 2


def test_muitos_itens():
    cache = LRUCache(100)
    for i in range(10_000):
        cache.put(i, i * 2)
    assert cache.get(9_999) == 19_998
    assert cache.get(0) == -1
