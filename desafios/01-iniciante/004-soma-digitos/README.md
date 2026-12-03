# 004 · Soma dos dígitos

**Nível:** Iniciante &nbsp;·&nbsp; **Dificuldade:** ⭐

## Enunciado

Escreva a função `soma_digitos(n)` que devolve a soma dos dígitos de um inteiro. Para números negativos, ignore o sinal.

## Exemplos

```python
soma_digitos(123)   # 6
soma_digitos(9999)  # 36
soma_digitos(-45)   # 9
```

## Como resolver

1. Abra o arquivo `solucao.py` e implemente o que está marcado com `pass`.
2. Rode os testes a partir da raiz do repositório:

```bash
pytest desafios/01-iniciante/004-soma-digitos
```

Quando tudo ficar verde, você concluiu o desafio. 🎉

<details>
<summary>💡 Dicas (abra só se travar)</summary>

- Dá pra resolver convertendo para string, ou com `// 10` e `% 10`. Tente das duas formas!
- `abs()` ajuda com o sinal.

</details>
