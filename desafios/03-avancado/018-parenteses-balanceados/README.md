# 018 · Parênteses balanceados

**Nível:** Avançado &nbsp;·&nbsp; **Dificuldade:** ⭐⭐⭐

## Enunciado

Escreva a função `balanceados(texto)` que diz se todos os `()`, `[]` e `{}` do texto abrem e fecham na ordem correta.

Outros caracteres são ignorados.

## Exemplos

```python
balanceados("()[]{}")   # True
balanceados("{[()]}")   # True
balanceados("(]")       # False
balanceados("((")       # False
balanceados(")(")       # False
```

## Como resolver

1. Abra o arquivo `solucao.py` e implemente o que está marcado com `pass`.
2. Rode os testes a partir da raiz do repositório:

```bash
pytest desafios/03-avancado/018-parenteses-balanceados
```

Quando tudo ficar verde, você concluiu o desafio. 🎉

<details>
<summary>💡 Dicas (abra só se travar)</summary>

- Esse problema pede uma **pilha** (LIFO). Em Python, uma `list` com `append` e `pop` serve.
- Ao ver um fechamento, o topo da pilha precisa ser o abertura correspondente.

</details>
