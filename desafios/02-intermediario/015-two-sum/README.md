# 015 · Two Sum

**Nível:** Intermediário &nbsp;·&nbsp; **Dificuldade:** ⭐⭐

## Enunciado

Escreva a função `two_sum(numeros, alvo)` que devolve uma tupla `(i, j)` com os **índices** de dois elementos diferentes cuja soma é `alvo`, com `i < j`.

Se não existir par, devolva `None`. Existe no máximo uma resposta válida nos testes.

## Exemplos

```python
two_sum([2, 7, 11, 15], 9)   # (0, 1)
two_sum([3, 2, 4], 6)        # (1, 2)
two_sum([1, 2, 3], 10)       # None
```

## Como resolver

1. Abra o arquivo `solucao.py` e implemente o que está marcado com `pass`.
2. Rode os testes a partir da raiz do repositório:

```bash
pytest desafios/02-intermediario/015-two-sum
```

Quando tudo ficar verde, você concluiu o desafio. 🎉

<details>
<summary>💡 Dicas (abra só se travar)</summary>

- Força bruta com dois `for` funciona, mas é O(n²).
- Com um dicionário `valor -> índice` dá pra resolver em uma passada.

</details>
