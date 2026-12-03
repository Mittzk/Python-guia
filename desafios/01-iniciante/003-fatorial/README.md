# 003 · Fatorial

**Nível:** Iniciante &nbsp;·&nbsp; **Dificuldade:** ⭐

## Enunciado

Escreva a função `fatorial(n)` que devolve `n!` (o produto de todos os inteiros de 1 até `n`).

- `0! = 1`
- Para `n` negativo, lance `ValueError`.

## Exemplos

```python
fatorial(5)   # 120
fatorial(0)   # 1
fatorial(-1)  # ValueError
```

## Como resolver

1. Abra o arquivo `solucao.py` e implemente o que está marcado com `pass`.
2. Rode os testes a partir da raiz do repositório:

```bash
pytest desafios/01-iniciante/003-fatorial
```

Quando tudo ficar verde, você concluiu o desafio. 🎉

<details>
<summary>💡 Dicas (abra só se travar)</summary>

- Comece com um acumulador valendo 1.
- Depois que resolver com `for`, tente de forma recursiva.

</details>
