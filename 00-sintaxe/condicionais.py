"""Condicionais: if, elif, else.

Rode com: python 00-sintaxe/condicionais.py
"""

nota = 7.5

# --- if / elif / else --------------------------------------------------
# A indentação (4 espaços) é o que define o bloco em Python.
if nota >= 9:
    print("Excelente")
elif nota >= 7:
    print("Aprovado")
elif nota >= 5:
    print("Recuperação")
else:
    print("Reprovado")

# --- Operadores de comparação -----------------------------------------
# ==  igual      !=  diferente
# >   maior      <   menor       >=  maior ou igual     <=  menor ou igual
print(3 == 3, 3 != 4, 5 > 2)

# --- Operadores lógicos ------------------------------------------------
idade = 20
tem_carteira = True
if idade >= 18 and tem_carteira:
    print("Pode dirigir")

if idade < 12 or idade > 65:
    print("Entrada com desconto")

if not tem_carteira:
    print("Precisa tirar a carteira")

# --- Comparação encadeada (só no Python!) -----------------------------
if 18 <= idade < 60:
    print("Adulto")

# --- Operador `in` -----------------------------------------------------
if "a" in "banana":
    print("Tem 'a' em banana")

if 3 in [1, 2, 3]:
    print("3 está na lista")

# --- Expressão condicional (if em uma linha) --------------------------
status = "maior" if idade >= 18 else "menor"
print(status)

# --- Valores "falsy": tratados como False ------------------------------
# 0, 0.0, "", [], {}, set(), None
lista = []
if not lista:
    print("Lista vazia")

# --- match / case (Python 3.10+) --------------------------------------
comando = "sair"
match comando:
    case "entrar":
        print("Entrando...")
    case "sair":
        print("Saindo...")
    case _:
        print("Comando desconhecido")
