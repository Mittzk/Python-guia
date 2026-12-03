# Mini projetos

Projetos maiores para juntar tudo o que você aprendeu. Aqui não tem teste pronto: crie sua própria pasta (ex.: `forca/`) e vá evoluindo por etapas.

## 1. Jogo da forca ⭐⭐

**Objetivo:** jogo de terminal onde o jogador adivinha uma palavra letra por letra.

- Sorteie uma palavra de uma lista.
- Mostre a palavra com `_` nas letras ainda não descobertas.
- Limite de 6 erros; mostre as letras já tentadas.
- **Bônus:** carregue as palavras de um arquivo `.txt`; desenhe o boneco em ASCII.

*Conceitos:* laços, strings, listas, `random`, funções.

## 2. To-do list em CLI ⭐⭐

**Objetivo:** gerenciar tarefas pelo terminal.

- Comandos: `adicionar`, `listar`, `concluir`, `remover`.
- Salve as tarefas em um arquivo JSON, para não perder ao fechar.
- **Bônus:** prioridades, datas de vencimento, uso do `argparse`.

*Conceitos:* dicionários, JSON, arquivos, `argparse`.

## 3. Gerenciador de contatos ⭐⭐⭐

**Objetivo:** agenda com nome, telefone e e-mail.

- CRUD completo (criar, listar, buscar, editar, remover).
- Persistência em **SQLite** (módulo `sqlite3`).
- Validação de telefone e e-mail.
- **Bônus:** exportar para CSV; testes com `pytest`.

*Conceitos:* classes, banco de dados, exceções, testes.

## 4. Web scraper simples ⭐⭐⭐

**Objetivo:** coletar dados de uma página pública.

- Use `requests` e `BeautifulSoup`.
- Extraia títulos e links de uma página (ex.: notícias, vagas, livros).
- Salve o resultado em CSV.
- Respeite o `robots.txt` e coloque pausas entre requisições.

*Conceitos:* HTTP, parsing de HTML, CSV, pacotes externos.

## 5. Mini API com FastAPI ⭐⭐⭐⭐

**Objetivo:** expor uma API REST para um dos projetos anteriores (ex.: to-do list).

- Rotas `GET`, `POST`, `PUT`, `DELETE`.
- Modelos de dados com Pydantic.
- Documentação automática em `/docs`.
- **Bônus:** autenticação simples; testes com `TestClient`.

*Conceitos:* APIs, tipagem, validação, arquitetura.
