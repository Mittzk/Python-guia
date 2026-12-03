# 017 · Cifra de César

**Nível:** Intermediário &nbsp;·&nbsp; **Dificuldade:** ⭐⭐

## Enunciado

Escreva a função `cifra_cesar(texto, deslocamento)` que desloca cada letra do alfabeto (`a-z` e `A-Z`) `deslocamento` posições para frente, voltando ao início após o `z`.

- Mantenha maiúsculas e minúsculas.
- Qualquer outro caractere (números, espaços, acentos, pontuação) fica **igual**.
- Deslocamento negativo decifra.

## Exemplos

```python
cifra_cesar("abc", 3)       # "def"
cifra_cesar("xyz", 3)       # "abc"
cifra_cesar("Python!", 1)   # "Qzuipo!"
cifra_cesar("def", -3)      # "abc"
```

## Como resolver

1. Abra o arquivo `solucao.py` e implemente o que está marcado com `pass`.
2. Rode os testes a partir da raiz do repositório:

```bash
pytest desafios/02-intermediario/017-cifra-cesar
```

Quando tudo ficar verde, você concluiu o desafio. 🎉

<details>
<summary>💡 Dicas (abra só se travar)</summary>

- `ord()` e `chr()` convertem entre letra e número.
- O operador `%` resolve a volta ao início do alfabeto.

</details>
