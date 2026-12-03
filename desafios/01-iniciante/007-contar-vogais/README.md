# 007 · Contar vogais

**Nível:** Iniciante &nbsp;·&nbsp; **Dificuldade:** ⭐

## Enunciado

Escreva a função `contar_vogais(texto)` que conta quantas vogais existem no texto.

Considere maiúsculas, minúsculas **e vogais acentuadas** (`á é í ó ú â ê ô ã õ à`...).

## Exemplos

```python
contar_vogais("python")    # 1
contar_vogais("Banana")    # 3
contar_vogais("Olá, você") # 4
```

## Como resolver

1. Abra o arquivo `solucao.py` e implemente o que está marcado com `pass`.
2. Rode os testes a partir da raiz do repositório:

```bash
pytest desafios/01-iniciante/007-contar-vogais
```

Quando tudo ficar verde, você concluiu o desafio. 🎉

<details>
<summary>💡 Dicas (abra só se travar)</summary>

- Monte uma string com todas as vogais e use `in`.
- Passe o texto para minúsculas antes de comparar.

</details>
