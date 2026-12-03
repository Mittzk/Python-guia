# 011 · Fibonacci

**Nível:** Intermediário &nbsp;·&nbsp; **Dificuldade:** ⭐⭐

## Enunciado

Escreva a função `fibonacci(n)` que devolve uma lista com os **primeiros `n`** números da sequência de Fibonacci, começando em `0`.

Para `n` negativo, lance `ValueError`.

## Exemplos

```python
fibonacci(0)   # []
fibonacci(1)   # [0]
fibonacci(10)  # [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
```

## Como resolver

1. Abra o arquivo `solucao.py` e implemente o que está marcado com `pass`.
2. Rode os testes a partir da raiz do repositório:

```bash
pytest desafios/02-intermediario/011-fibonacci
```

Quando tudo ficar verde, você concluiu o desafio. 🎉

<details>
<summary>💡 Dicas (abra só se travar)</summary>

- Cada termo é a soma dos dois anteriores.
- A versão recursiva ingênua é lenta. Pense em iteração ou memoização.

</details>
