# 016 · Validar CPF

**Nível:** Intermediário &nbsp;·&nbsp; **Dificuldade:** ⭐⭐

## Enunciado

Escreva a função `validar_cpf(cpf)` que diz se um CPF é válido.

**Regras:**

1. Aceite com ou sem pontuação (`529.982.247-25` ou `52998224725`).
2. Deve ter exatamente 11 dígitos.
3. Rejeite sequências com todos os dígitos iguais (`111.111.111-11`).
4. Os dois últimos dígitos são verificadores:
   - 1º: multiplique os 9 primeiros dígitos por `10, 9, 8, ..., 2`, some, calcule `(soma * 10) % 11` e, se der 10, use 0.
   - 2º: o mesmo, mas com os 10 primeiros dígitos e pesos `11, 10, ..., 2`.

## Exemplos

```python
validar_cpf("529.982.247-25")  # True
validar_cpf("52998224725")     # True
validar_cpf("529.982.247-26")  # False
validar_cpf("111.111.111-11")  # False
```

## Como resolver

1. Abra o arquivo `solucao.py` e implemente o que está marcado com `pass`.
2. Rode os testes a partir da raiz do repositório:

```bash
pytest desafios/02-intermediario/016-validar-cpf
```

Quando tudo ficar verde, você concluiu o desafio. 🎉

<details>
<summary>💡 Dicas (abra só se travar)</summary>

- Extraia só os dígitos com `[c for c in cpf if c.isdigit()]`.
- Crie uma função auxiliar que calcula um dígito verificador e reutilize para os dois.

</details>
