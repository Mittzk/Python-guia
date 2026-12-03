# 🐍 Python na Prática

Repositório para **aprender e treinar Python** do zero ao avançado: uma referência rápida de sintaxe e uma coleção de desafios clássicos com **testes automáticos**, para você saber na hora se acertou.

## Como funciona

1. Escolha um desafio em `desafios/`.
2. Leia o `README.md` dele.
3. Escreva sua solução no `solucao.py`.
4. Rode o `pytest` e veja se passou.

Sem gabarito colado na tela: as soluções de referência ficam separadas na pasta `solucoes/`. Só abra depois de tentar!

## Começando

Requisitos: **Python 3.10 ou superior**.

```bash
git clone <url-do-seu-repositorio>
cd python-pratica

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

pip install -r requirements.txt
```

Rodando um desafio:

```bash
pytest desafios/01-iniciante/001-fizzbuzz
```

> ⚠️ Rode **um desafio por vez**. Todos usam o nome `solucao.py`, então rodar a pasta inteira de uma vez causa conflito de nomes no pytest.

Vendo seu progresso geral:

```bash
python scripts/progresso.py
```

## Estrutura

```
python-pratica/
├── 00-sintaxe/        # referência rápida com exemplos executáveis
├── desafios/
│   ├── 01-iniciante/
│   ├── 02-intermediario/
│   ├── 03-avancado/
│   └── 04-projetos/   # ideias de projetos maiores
├── solucoes/          # soluções de referência (spoiler!)
├── scripts/           # progresso, verificação e criação de desafios
└── CONTRIBUTING.md
```

## Sintaxe

Cada arquivo de `00-sintaxe/` pode ser executado direto (`python 00-sintaxe/lacos.py`) e tem comentários explicando cada trecho. Sugestão de ordem:

1. `variaveis_tipos.py`
2. `condicionais.py`
3. `lacos.py`
4. `funcoes.py`
5. `listas_dicts_sets.py`
6. `strings.py`
7. `arquivos_excecoes.py`
8. `classes_poo.py`

## Desafios

Marque os que você já completou. 😉

### Iniciante

- [ ] [001 · FizzBuzz](desafios/01-iniciante/001-fizzbuzz/README.md) ⭐
- [ ] [002 · Par ou ímpar](desafios/01-iniciante/002-par-ou-impar/README.md) ⭐
- [ ] [003 · Fatorial](desafios/01-iniciante/003-fatorial/README.md) ⭐
- [ ] [004 · Soma dos dígitos](desafios/01-iniciante/004-soma-digitos/README.md) ⭐
- [ ] [005 · Inverter string](desafios/01-iniciante/005-inverter-string/README.md) ⭐
- [ ] [006 · Palíndromo](desafios/01-iniciante/006-palindromo/README.md) ⭐
- [ ] [007 · Contar vogais](desafios/01-iniciante/007-contar-vogais/README.md) ⭐
- [ ] [008 · Maior número de uma lista](desafios/01-iniciante/008-maior-numero/README.md) ⭐
- [ ] [009 · Tabuada](desafios/01-iniciante/009-tabuada/README.md) ⭐
- [ ] [010 · Conversor de temperatura](desafios/01-iniciante/010-conversor-temperatura/README.md) ⭐

### Intermediário

- [ ] [011 · Fibonacci](desafios/02-intermediario/011-fibonacci/README.md) ⭐⭐
- [ ] [012 · Números primos](desafios/02-intermediario/012-primos/README.md) ⭐⭐
- [ ] [013 · Anagramas](desafios/02-intermediario/013-anagramas/README.md) ⭐⭐
- [ ] [014 · Contagem de palavras](desafios/02-intermediario/014-contagem-palavras/README.md) ⭐⭐
- [ ] [015 · Two Sum](desafios/02-intermediario/015-two-sum/README.md) ⭐⭐
- [ ] [016 · Validar CPF](desafios/02-intermediario/016-validar-cpf/README.md) ⭐⭐
- [ ] [017 · Cifra de César](desafios/02-intermediario/017-cifra-cesar/README.md) ⭐⭐

### Avançado

- [ ] [018 · Parênteses balanceados](desafios/03-avancado/018-parenteses-balanceados/README.md) ⭐⭐⭐
- [ ] [019 · Busca binária](desafios/03-avancado/019-busca-binaria/README.md) ⭐⭐⭐
- [ ] [020 · Merge Sort](desafios/03-avancado/020-merge-sort/README.md) ⭐⭐⭐
- [ ] [021 · LRU Cache](desafios/03-avancado/021-lru-cache/README.md) ⭐⭐⭐⭐

### Projetos

Veja [`desafios/04-projetos`](desafios/04-projetos/README.md): jogo da forca, to-do list em CLI, gerenciador de contatos, web scraper e mini API.

## Quer contribuir?

Novos desafios são muito bem-vindos! Leia o [CONTRIBUTING.md](CONTRIBUTING.md); tem até um script que cria o esqueleto do desafio pra você.

## Licença

[MIT](LICENSE)
