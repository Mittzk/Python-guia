# 001 · FizzBuzz

**Nível:** Iniciante &nbsp;·&nbsp; **Dificuldade:** ⭐

## Enunciado

Escreva a função `fizzbuzz(n)` que devolve uma lista de strings de `1` até `n` (inclusive), seguindo as regras:

- múltiplos de 3 viram `"Fizz"`
- múltiplos de 5 viram `"Buzz"`
- múltiplos de 3 **e** 5 viram `"FizzBuzz"`
- os demais viram o próprio número, como string

## Exemplos

```python
fizzbuzz(5)   # ["1", "2", "Fizz", "4", "Buzz"]
fizzbuzz(15)[-1]   # "FizzBuzz"
```

## Como resolver

1. Abra o arquivo `solucao.py` e implemente o que está marcado com `pass`.
2. Rode os testes a partir da raiz do repositório:

```bash
pytest desafios/01-iniciante/001-fizzbuzz
```

Quando tudo ficar verde, você concluiu o desafio. 🎉

<details>
<summary>💡 Dicas (abra só se travar)</summary>

- O operador `%` devolve o resto da divisão.
- Teste primeiro o caso do 15 (3 e 5 ao mesmo tempo).

</details>
