# 008 · Maior número de uma lista

**Nível:** Iniciante &nbsp;·&nbsp; **Dificuldade:** ⭐

## Enunciado

Escreva a função `maior_numero(numeros)` que devolve o maior valor da lista **sem usar `max()`**.

Se a lista estiver vazia, lance `ValueError`.

## Exemplos

```python
maior_numero([3, 1, 4, 1, 5, 9, 2, 6])  # 9
maior_numero([-5, -2, -9])              # -2
maior_numero([])                        # ValueError
```

## Como resolver

1. Abra o arquivo `solucao.py` e implemente o que está marcado com `pass`.
2. Rode os testes a partir da raiz do repositório:

```bash
pytest desafios/01-iniciante/008-maior-numero
```

Quando tudo ficar verde, você concluiu o desafio. 🎉

<details>
<summary>💡 Dicas (abra só se travar)</summary>

- Guarde o maior valor visto até agora e atualize durante o `for`.
- Cuidado: começar com `0` quebra listas só de negativos.

</details>
