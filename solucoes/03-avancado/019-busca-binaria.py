def busca_binaria(lista: list[int], alvo: int) -> int:
    esquerda, direita = 0, len(lista) - 1
    while esquerda <= direita:
        meio = (esquerda + direita) // 2
        if lista[meio] == alvo:
            return meio
        if lista[meio] < alvo:
            esquerda = meio + 1
        else:
            direita = meio - 1
    return -1
