"""Estruturas de dados: list, tuple, dict e set.

Rode com: python 00-sintaxe/listas_dicts_sets.py
"""

# ======================= LISTAS (mutáveis, ordenadas) ===================
numeros = [10, 20, 30]
numeros.append(40)          # adiciona no fim
numeros.insert(0, 5)        # insere numa posição
numeros.remove(20)          # remove pelo valor
ultimo = numeros.pop()      # remove e devolve o último
print(numeros, ultimo)

print(numeros[0], numeros[-1])   # primeiro e último
print(numeros[1:3])              # fatiamento [início:fim)
print(numeros[::-1])             # invertida
print(len(numeros), sum(numeros), min(numeros), max(numeros))

desordenada = [3, 1, 2]
desordenada.sort()                      # ordena a própria lista
print(sorted([3, 1, 2], reverse=True))  # cria lista nova ordenada
print([1, 2] + [3])                     # concatenação
print([0] * 3)                          # [0, 0, 0]

# ======================= TUPLAS (imutáveis) =============================
ponto = (3, 4)
x, y = ponto                # desempacotamento
print(x, y)
# ponto[0] = 1              # erro! tuplas não mudam

# ======================= DICIONÁRIOS (chave -> valor) ===================
pessoa = {"nome": "Ana", "idade": 30}
pessoa["cidade"] = "Maceió"          # adiciona/atualiza
print(pessoa["nome"])
print(pessoa.get("email", "sem email"))   # .get evita KeyError
print("idade" in pessoa)                  # testa chave

for chave, valor in pessoa.items():
    print(chave, "->", valor)

print(list(pessoa.keys()), list(pessoa.values()))
del pessoa["idade"]

# dict comprehension
quadrados = {n: n ** 2 for n in range(1, 5)}
print(quadrados)

# contando ocorrências
contagem = {}
for letra in "banana":
    contagem[letra] = contagem.get(letra, 0) + 1
print(contagem)     # {'b': 1, 'a': 3, 'n': 2}

# ======================= SETS (únicos, sem ordem) =======================
unicos = {1, 2, 2, 3, 3, 3}
print(unicos)                 # {1, 2, 3}
print(set([1, 1, 2]))         # remove duplicatas de uma lista

a = {1, 2, 3}
b = {3, 4, 5}
print(a | b)    # união
print(a & b)    # interseção
print(a - b)    # diferença
print(2 in a)   # busca muito rápida

# ======================= COPIAR COM CUIDADO =============================
original = [1, 2, 3]
referencia = original        # NÃO copia: as duas apontam para a mesma lista
copia = original.copy()      # copia de verdade
referencia.append(4)
print(original, copia)       # [1, 2, 3, 4] [1, 2, 3]

# ======================= LISTAS ANINHADAS ===============================
matriz = [[1, 2, 3], [4, 5, 6]]
print(matriz[1][2])          # 6
