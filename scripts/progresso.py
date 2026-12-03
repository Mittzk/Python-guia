"""Mostra quais desafios já estão passando nos testes.

Uso (a partir da raiz do repositório):
    python scripts/progresso.py
"""
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DESAFIOS = RAIZ / "desafios"


def passou(pasta: Path) -> bool:
    resultado = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-x", "-p", "no:cacheprovider"],
        cwd=pasta,
        capture_output=True,
        text=True,
    )
    return resultado.returncode == 0


def main():
    total = feitos = 0
    for nivel in sorted(p for p in DESAFIOS.iterdir() if p.is_dir()):
        pastas = sorted(p for p in nivel.iterdir() if (p / "test_solucao.py").exists())
        if not pastas:
            continue
        print(f"\n== {nivel.name} ==")
        for pasta in pastas:
            ok = passou(pasta)
            total += 1
            feitos += ok
            print(f"  {'✅' if ok else '⬜'} {pasta.name}")
    print(f"\nProgresso: {feitos}/{total} desafios concluídos")


if __name__ == "__main__":
    main()
