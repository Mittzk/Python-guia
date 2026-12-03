# 013 · Anagramas

**Nível:** Intermediário &nbsp;·&nbsp; **Dificuldade:** ⭐⭐

## Enunciado

Escreva a função `sao_anagramas(a, b)` que diz se duas strings são anagramas uma da outra.

Ignore **espaços e diferença entre maiúsculas e minúsculas**.

## Exemplos

```python
sao_anagramas("amor", "roma")             # True
sao_anagramas("Listen", "Silent")         # True
sao_anagramas("a gentleman", "elegant man")  # True
sao_anagramas("casa", "caso")             # False
```

## Como resolver

1. Abra o arquivo `solucao.py` e implemente o que está marcado com `pass`.
2. Rode os testes a partir da raiz do repositório:

```bash
pytest desafios/02-intermediario/013-anagramas
```

Quando tudo ficar verde, você concluiu o desafio. 🎉

<details>
<summary>💡 Dicas (abra só se travar)</summary>

- Se as letras ordenadas são iguais, são anagramas.
- Veja também `collections.Counter`.

</details>
