# Como contribuir

Obrigado por querer ajudar! O jeito mais comum de contribuir é **adicionando um desafio novo**.

## Criando um desafio

Use o script, que cria toda a estrutura:

```bash
python scripts/novo_desafio.py 022 "Nome do desafio" intermediario
```

Níveis aceitos: `iniciante`, `intermediario`, `avancado`.

Ele cria:

```
desafios/<nivel>/022-nome-do-desafio/
├── README.md          # enunciado (preencha)
├── solucao.py         # template com a função vazia (preencha)
└── test_solucao.py    # testes (preencha)
solucoes/<nivel>/022-nome-do-desafio.py   # sua solução de referência
```

## Checklist antes de abrir o PR

- [ ] O enunciado é claro e tem **exemplos** de entrada e saída.
- [ ] O `solucao.py` tem assinatura, *type hints* e docstring, e o corpo é só `pass`.
- [ ] Os testes cobrem: caso básico, casos de borda (vazio, zero, negativo) e, se fizer sentido, um caso grande.
- [ ] Os testes **falham** com o template (`pass`) e **passam** com a sua solução.
- [ ] O desafio foi adicionado à lista no `README.md`.
- [ ] `python scripts/verificar_solucoes.py` roda sem erros.

## Padrões

- Nomes de funções e variáveis em **português**, em `snake_case`.
- Numeração sequencial (`022`, `023`...), independente do nível.
- Dificuldade: ⭐ iniciante · ⭐⭐ intermediário · ⭐⭐⭐ avançado · ⭐⭐⭐⭐ desafiador.
- Mantenha cada desafio focado em **uma ideia principal**.
- Dicas devem guiar, não entregar a resposta.

## Outras formas de ajudar

- Corrigir erros de português ou de explicação.
- Melhorar os exemplos de `00-sintaxe/`.
- Sugerir ou escrever ideias de projetos.
- Adicionar casos de teste que pegam soluções erradas.
