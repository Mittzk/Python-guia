# 019 · Busca binária

**Nível:** Avançado &nbsp;·&nbsp; **Dificuldade:** ⭐⭐⭐

## Enunciado

Escreva a função `busca_binaria(lista, alvo)` que recebe uma lista **ordenada** e devolve o índice de `alvo`, ou `-1` se não existir.

Os testes verificam que você **não percorre a lista toda**: em 1 milhão de elementos, uma busca binária faz algumas dezenas de leituras, enquanto uma busca linear faria centenas de milhares.

## Exemplos

```python
busca_binaria([1, 3, 5, 7, 9], 7)   # 3
busca_binaria([1, 3, 5, 7, 9], 4)   # -1
```

## Como resolver

1. Abra o arquivo `solucao.py` e implemente o que está marcado com `pass`.
2. Rode os testes a partir da raiz do repositório:

```bash
pytest desafios/03-avancado/019-busca-binaria
```

Quando tudo ficar verde, você concluiu o desafio. 🎉

<details>
<summary>💡 Dicas (abra só se travar)</summary>

- Mantenha dois ponteiros, `esquerda` e `direita`, e olhe sempre para o meio.
- Se o meio é menor que o alvo, descarte a metade esquerda; se é maior, a direita.

</details>
