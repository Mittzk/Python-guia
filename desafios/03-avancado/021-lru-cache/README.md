# 021 · LRU Cache

**Nível:** Avançado &nbsp;·&nbsp; **Dificuldade:** ⭐⭐⭐⭐

## Enunciado

Implemente a classe `LRUCache` (*Least Recently Used*): um cache com capacidade fixa que, ao encher, descarta o item **usado há mais tempo**.

- `LRUCache(capacidade)`: cria o cache.
- `get(chave)`: devolve o valor, ou `-1` se não existir. Conta como "uso".
- `put(chave, valor)`: insere ou atualiza. Também conta como "uso". Se passar da capacidade, remove o menos recentemente usado.

Tanto `get` quanto `put` devem rodar em **O(1)**.

## Exemplos

```python
cache = LRUCache(2)
cache.put("a", 1)
cache.put("b", 2)
cache.get("a")      # 1  (agora "b" é o menos usado)
cache.put("c", 3)   # remove "b"
cache.get("b")      # -1
```

## Como resolver

1. Abra o arquivo `solucao.py` e implemente o que está marcado com `pass`.
2. Rode os testes a partir da raiz do repositório:

```bash
pytest desafios/03-avancado/021-lru-cache
```

Quando tudo ficar verde, você concluiu o desafio. 🎉

<details>
<summary>💡 Dicas (abra só se travar)</summary>

- `collections.OrderedDict` tem `move_to_end()` e `popitem(last=False)`.
- Desafio extra: implemente sem `OrderedDict`, com dicionário + lista duplamente encadeada.

</details>
