# 012 · Números primos

**Nível:** Intermediário &nbsp;·&nbsp; **Dificuldade:** ⭐⭐

## Enunciado

Escreva a função `primos_ate(n)` que devolve a lista de todos os números primos de `2` até `n` (inclusive), em ordem crescente.

## Exemplos

```python
primos_ate(1)    # []
primos_ate(20)   # [2, 3, 5, 7, 11, 13, 17, 19]
```

## Como resolver

1. Abra o arquivo `solucao.py` e implemente o que está marcado com `pass`.
2. Rode os testes a partir da raiz do repositório:

```bash
pytest desafios/02-intermediario/012-primos
```

Quando tudo ficar verde, você concluiu o desafio. 🎉

<details>
<summary>💡 Dicas (abra só se travar)</summary>

- Um primo só é divisível por 1 e por ele mesmo.
- Pesquise o **Crivo de Eratóstenes**: ele passa fácil no teste com n = 10.000.

</details>
