# 009 · Tabuada

**Nível:** Iniciante &nbsp;·&nbsp; **Dificuldade:** ⭐

## Enunciado

Escreva a função `tabuada(n, ate=10)` que devolve uma lista de strings com a tabuada de `n`, de 1 até `ate`.

Formato de cada linha: `"<n> x <i> = <resultado>"`.

## Exemplos

```python
tabuada(5, ate=3)
# ["5 x 1 = 5", "5 x 2 = 10", "5 x 3 = 15"]

len(tabuada(2))  # 10
```

## Como resolver

1. Abra o arquivo `solucao.py` e implemente o que está marcado com `pass`.
2. Rode os testes a partir da raiz do repositório:

```bash
pytest desafios/01-iniciante/009-tabuada
```

Quando tudo ficar verde, você concluiu o desafio. 🎉

<details>
<summary>💡 Dicas (abra só se travar)</summary>

- f-strings deixam isso bem limpo: `f"{n} x {i} = {n * i}"`.
- O parâmetro `ate` tem valor padrão 10.

</details>
