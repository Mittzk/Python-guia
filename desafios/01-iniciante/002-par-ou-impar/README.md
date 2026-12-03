# 002 · Par ou ímpar

**Nível:** Iniciante &nbsp;·&nbsp; **Dificuldade:** ⭐

## Enunciado

Escreva a função `par_ou_impar(n)` que recebe um inteiro e devolve a string `"par"` ou `"impar"` (sem acento).

## Exemplos

```python
par_ou_impar(4)    # "par"
par_ou_impar(7)    # "impar"
par_ou_impar(0)    # "par"
par_ou_impar(-3)   # "impar"
```

## Como resolver

1. Abra o arquivo `solucao.py` e implemente o que está marcado com `pass`.
2. Rode os testes a partir da raiz do repositório:

```bash
pytest desafios/01-iniciante/002-par-ou-impar
```

Quando tudo ficar verde, você concluiu o desafio. 🎉

<details>
<summary>💡 Dicas (abra só se travar)</summary>

- Um número é par quando o resto da divisão por 2 é 0.
- Em Python, `-3 % 2` vale `1`.

</details>
