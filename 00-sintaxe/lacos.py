"""Laços de repetição: for e while.

Rode com: python 00-sintaxe/lacos.py
"""

# --- for com range -----------------------------------------------------
for i in range(3):           # 0, 1, 2
    print("i =", i)

for i in range(1, 6):        # 1 até 5
    print(i, end=" ")
print()

for i in range(10, 0, -3):   # 10, 7, 4, 1  (início, fim, passo)
    print(i, end=" ")
print()

# --- for sobre coleções -----------------------------------------------
frutas = ["maçã", "banana", "uva"]
for fruta in frutas:
    print(fruta)

for letra in "abc":
    print(letra)

# --- enumerate: índice + valor ----------------------------------------
for indice, fruta in enumerate(frutas):
    print(indice, fruta)

for indice, fruta in enumerate(frutas, start=1):
    print(f"{indice}. {fruta}")

# --- zip: percorrer duas listas juntas --------------------------------
nomes = ["Ana", "Bia", "Caio"]
notas = [9, 7, 8]
for nome, nota in zip(nomes, notas):
    print(nome, nota)

# --- while -------------------------------------------------------------
contador = 3
while contador > 0:
    print("contagem:", contador)
    contador -= 1

# --- break e continue -------------------------------------------------
for n in range(10):
    if n == 3:
        continue     # pula para a próxima volta
    if n == 6:
        break        # sai do laço
    print(n, end=" ")
print()

# --- else no laço: roda se NÃO houve break ----------------------------
for n in [2, 4, 6]:
    if n % 2 != 0:
        print("achou ímpar")
        break
else:
    print("todos são pares")

# --- list comprehension: laço em uma linha ----------------------------
quadrados = [n ** 2 for n in range(1, 6)]
print(quadrados)           # [1, 4, 9, 16, 25]

pares = [n for n in range(10) if n % 2 == 0]
print(pares)               # [0, 2, 4, 6, 8]

# --- laços aninhados --------------------------------------------------
for linha in range(1, 4):
    for coluna in range(1, 4):
        print(linha * coluna, end="\t")
    print()
