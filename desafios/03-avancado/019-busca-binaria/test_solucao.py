from solucao import busca_binaria


class ListaContada(list):
    """Lista que conta quantas vezes um elemento é lido."""

    acessos = 0

    def __getitem__(self, i):
        ListaContada.acessos += 1
        return super().__getitem__(i)


def test_encontra():
    lista = [1, 3, 5, 7, 9]
    assert busca_binaria(lista, 1) == 0
    assert busca_binaria(lista, 7) == 3
    assert busca_binaria(lista, 9) == 4


def test_nao_encontra():
    lista = [1, 3, 5, 7, 9]
    assert busca_binaria(lista, 0) == -1
    assert busca_binaria(lista, 4) == -1
    assert busca_binaria(lista, 10) == -1


def test_lista_vazia_e_um_elemento():
    assert busca_binaria([], 1) == -1
    assert busca_binaria([5], 5) == 0
    assert busca_binaria([5], 6) == -1


def test_todos_os_indices():
    lista = list(range(0, 200, 2))
    for i, valor in enumerate(lista):
        assert busca_binaria(lista, valor) == i


def test_eficiencia():
    lista = ListaContada(range(1_000_000))
    ListaContada.acessos = 0
    assert busca_binaria(lista, 765_432) == 765_432
    assert ListaContada.acessos <= 100  # linear faria ~765 mil
