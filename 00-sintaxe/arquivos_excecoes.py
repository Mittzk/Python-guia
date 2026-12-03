"""Arquivos e tratamento de exceções.

Rode com: python 00-sintaxe/arquivos_excecoes.py
"""

import json
from pathlib import Path

# --- Exceções: try / except / else / finally -------------------------
try:
    resultado = 10 / 0
except ZeroDivisionError:
    print("Não dá pra dividir por zero")

try:
    numero = int("abc")
except ValueError as erro:
    print("Valor inválido:", erro)
else:
    print("Só roda se NÃO houve erro")
finally:
    print("Sempre roda (limpeza)")

# Vários tipos de erro
try:
    lista = [1, 2, 3]
    print(lista[10])
except (IndexError, KeyError) as erro:
    print("Erro de acesso:", erro)

# --- Lançando seus próprios erros ------------------------------------
def dividir(a, b):
    if b == 0:
        raise ValueError("b não pode ser zero")
    return a / b


try:
    dividir(1, 0)
except ValueError as erro:
    print("Capturado:", erro)

# --- Erro personalizado ----------------------------------------------
class SaldoInsuficiente(Exception):
    pass


try:
    raise SaldoInsuficiente("Saldo menor que o valor do saque")
except SaldoInsuficiente as erro:
    print(erro)

# --- Arquivos de texto ------------------------------------------------
# `with` fecha o arquivo automaticamente, mesmo se der erro.
pasta = Path(__file__).parent / "_tmp"
pasta.mkdir(exist_ok=True)
arquivo = pasta / "exemplo.txt"

with open(arquivo, "w", encoding="utf-8") as f:   # "w" = escrever (apaga)
    f.write("primeira linha\n")
    f.write("segunda linha\n")

with open(arquivo, "a", encoding="utf-8") as f:   # "a" = acrescentar
    f.write("terceira linha\n")

with open(arquivo, "r", encoding="utf-8") as f:   # "r" = ler
    for linha in f:
        print(linha.strip())

# Atalhos do pathlib
print(arquivo.read_text(encoding="utf-8").splitlines())
print(arquivo.exists(), arquivo.name, arquivo.suffix)

# --- Tratando arquivo inexistente ------------------------------------
try:
    open("nao_existe.txt").read()
except FileNotFoundError:
    print("Arquivo não encontrado")

# --- JSON -------------------------------------------------------------
dados = {"nome": "Ana", "notas": [9, 8.5], "ativa": True}
arquivo_json = pasta / "dados.json"
with open(arquivo_json, "w", encoding="utf-8") as f:
    json.dump(dados, f, ensure_ascii=False, indent=2)

with open(arquivo_json, encoding="utf-8") as f:
    carregado = json.load(f)
print(carregado["nome"])

# --- Limpando os arquivos criados ------------------------------------
arquivo.unlink()
arquivo_json.unlink()
pasta.rmdir()
