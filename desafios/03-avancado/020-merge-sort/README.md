# 020 · Merge Sort

**Nível:** Avançado &nbsp;·&nbsp; **Dificuldade:** ⭐⭐⭐

## Enunciado

Implemente o **Merge Sort**: `merge_sort(lista)` devolve uma **nova** lista ordenada, sem alterar a original.

Vale o desafio: **não use `sorted()` nem `.sort()`**.

## Exemplos

```python
merge_sort([5, 2, 9, 1])   # [1, 2, 5, 9]
merge_sort([])             # []
```

## Como resolver

1. Abra o arquivo `solucao.py` e implemente o que está marcado com `pass`.
2. Rode os testes a partir da raiz do repositório:

```bash
pytest desafios/03-avancado/020-merge-sort
```

Quando tudo ficar verde, você concluiu o desafio. 🎉

<details>
<summary>💡 Dicas (abra só se travar)</summary>

- Divida a lista no meio, ordene cada metade recursivamente e depois **intercale** as duas.
- O caso base é uma lista com 0 ou 1 elemento.

</details>
