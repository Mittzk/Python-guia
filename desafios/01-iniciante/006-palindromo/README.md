# 006 · Palíndromo

**Nível:** Iniciante &nbsp;·&nbsp; **Dificuldade:** ⭐

## Enunciado

Escreva a função `eh_palindromo(texto)` que diz se o texto se lê igual de trás pra frente.

Ignore **espaços, pontuação e diferença entre maiúsculas e minúsculas** (considere só letras e números).

## Exemplos

```python
eh_palindromo("arara")                       # True
eh_palindromo("Anotaram a data da maratona") # True
eh_palindromo("python")                      # False
```

## Como resolver

1. Abra o arquivo `solucao.py` e implemente o que está marcado com `pass`.
2. Rode os testes a partir da raiz do repositório:

```bash
pytest desafios/01-iniciante/006-palindromo
```

Quando tudo ficar verde, você concluiu o desafio. 🎉

<details>
<summary>💡 Dicas (abra só se travar)</summary>

- Primeiro limpe o texto: `.lower()` e mantenha só `c.isalnum()`.
- Depois compare com ele mesmo invertido.

</details>
