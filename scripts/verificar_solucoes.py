"""Confere se as soluções de referência passam nos testes de cada desafio.

Usado pelo GitHub Actions e por quem contribui com novos desafios.
Uso: python scripts/verificar_solucoes.py
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DESAFIOS = RAIZ / "desafios"
SOLUCOES = RAIZ / "solucoes"


def verificar(pasta: Path, solucao: Path) -> bool:
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copy(solucao, Path(tmp) / "solucao.py")
        shutil.copy(pasta / "test_solucao.py", Path(tmp) / "test_solucao.py")
        resultado = subprocess.run(
            [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"],
            cwd=tmp,
            capture_output=True,
            text=True,
        )
    if resultado.returncode != 0:
        print(resultado.stdout)
        print(resultado.stderr)
    return resultado.returncode == 0


def main():
    falhas = []
    total = 0
    for pasta in sorted(DESAFIOS.glob("*/*/")):
        if not (pasta / "test_solucao.py").exists():
            continue
        total += 1
        solucao = SOLUCOES / pasta.parent.name / f"{pasta.name}.py"
        if not solucao.exists():
            falhas.append(f"{pasta.name}: sem solução de referência em {solucao}")
            continue
        if verificar(pasta, solucao):
            print(f"OK    {pasta.name}")
        else:
            falhas.append(f"{pasta.name}: solução não passa nos testes")
            print(f"FALHA {pasta.name}")

    print(f"\n{total - len(falhas)}/{total} desafios verificados")
    if falhas:
        print("\nProblemas:")
        for f in falhas:
            print(" -", f)
        sys.exit(1)


if __name__ == "__main__":
    main()
