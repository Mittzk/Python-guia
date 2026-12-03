# 014 · Contagem de palavras

**Nível:** Intermediário &nbsp;·&nbsp; **Dificuldade:** ⭐⭐

## Enunciado

Escreva a função `contar_palavras(texto)` que devolve um dicionário `{palavra: quantidade}`.

- Tudo em **minúsculas**
- **Ignore a pontuação** (`. , ! ? ; :`)

## Exemplos

```python
contar_palavras("Olá, mundo! Olá...")
# {"olá": 2, "mundo": 1}
```

## Como resolver

1. Abra o arquivo `solucao.py` e implemente o que está marcado com `pass`.
2. Rode os testes a partir da raiz do repositório:

```bash
pytest desafios/02-intermediario/014-contagem-palavras
```

Quando tudo ficar verde, você concluiu o desafio. 🎉

<details>
<summary>💡 Dicas (abra só se travar)</summary>

- `re.findall(r"\w+", texto)` extrai as palavras.
- `dict.get(chave, 0) + 1` ou `collections.Counter` ajudam a contar.

</details>
