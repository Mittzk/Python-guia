# 010 · Conversor de temperatura

**Nível:** Iniciante &nbsp;·&nbsp; **Dificuldade:** ⭐

## Enunciado

Escreva duas funções:

- `celsius_para_fahrenheit(c)`
- `fahrenheit_para_celsius(f)`

Fórmula: `F = C * 9/5 + 32`.

## Exemplos

```python
celsius_para_fahrenheit(100)   # 212.0
fahrenheit_para_celsius(32)    # 0.0
celsius_para_fahrenheit(-40)   # -40.0
```

## Como resolver

1. Abra o arquivo `solucao.py` e implemente o que está marcado com `pass`.
2. Rode os testes a partir da raiz do repositório:

```bash
pytest desafios/01-iniciante/010-conversor-temperatura
```

Quando tudo ficar verde, você concluiu o desafio. 🎉

<details>
<summary>💡 Dicas (abra só se travar)</summary>

- A conversão inversa é `(F - 32) * 5/9`.
- Em testes com float, compare com `pytest.approx`.

</details>
