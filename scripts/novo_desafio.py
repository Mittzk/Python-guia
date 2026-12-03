"""Cria o esqueleto de um novo desafio.

Uso:
    python scripts/novo_desafio.py 022 "Nome do desafio" intermediario
"""
import re
import sys
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
NIVEIS = {
    "iniciante": "01-iniciante",
    "intermediario": "02-intermediario",
    "avancado": "03-avancado",
}


def slug(texto: str) -> str:
    texto = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", texto.lower()).strip("-")


def main():
    if len(sys.argv) != 4 or sys.argv[3] not in NIVEIS:
        print(__doc__)
        sys.exit(1)

    numero, titulo, nivel = sys.argv[1], sys.argv[2], sys.argv[3]
    pasta_nivel = NIVEIS[nivel]
    nome = f"{numero}-{slug(titulo)}"
    pasta = RAIZ / "desafios" / pasta_nivel / nome
    if pasta.exists():
        print(f"Já existe: {pasta}")
        sys.exit(1)
    pasta.mkdir(parents=True)

    (pasta / "README.md").write_text(
        f"# {numero} · {titulo}\n\n"
        f"**Nível:** {nivel.capitalize()} &nbsp;·&nbsp; **Dificuldade:** ⭐\n\n"
        "## Enunciado\n\nDescreva o problema aqui.\n\n"
        "## Exemplos\n\n```python\n# entrada -> saída\n```\n\n"
        "## Como resolver\n\n"
        "1. Abra o arquivo `solucao.py` e implemente o que está marcado com `pass`.\n"
        f"2. Rode: `pytest desafios/{pasta_nivel}/{nome}`\n\n"
        "<details>\n<summary>💡 Dicas (abra só se travar)</summary>\n\n"
        "- Dica 1\n\n</details>\n",
        encoding="utf-8",
    )
    (pasta / "solucao.py").write_text(
        'def funcao(x):\n    """Descreva o que a função faz."""\n    pass\n',
        encoding="utf-8",
    )
    (pasta / "test_solucao.py").write_text(
        "from solucao import funcao\n\n\n"
        "def test_basico():\n    assert funcao(1) == 1\n",
        encoding="utf-8",
    )

    destino_solucao = RAIZ / "solucoes" / pasta_nivel / f"{nome}.py"
    destino_solucao.parent.mkdir(parents=True, exist_ok=True)
    destino_solucao.write_text("def funcao(x):\n    return x\n", encoding="utf-8")

    print(f"Criado: {pasta.relative_to(RAIZ)}")
    print(f"Criado: {destino_solucao.relative_to(RAIZ)}")
    print("Agora preencha o README, os testes e a solução. Não esqueça de listar no README principal.")


if __name__ == "__main__":
    main()
