from collections import OrderedDict


class LRUCache:
    def __init__(self, capacidade: int):
        self.capacidade = capacidade
        self._dados: OrderedDict = OrderedDict()

    def get(self, chave):
        if chave not in self._dados:
            return -1
        self._dados.move_to_end(chave)
        return self._dados[chave]

    def put(self, chave, valor) -> None:
        if chave in self._dados:
            self._dados.move_to_end(chave)
        self._dados[chave] = valor
        if len(self._dados) > self.capacidade:
            self._dados.popitem(last=False)
