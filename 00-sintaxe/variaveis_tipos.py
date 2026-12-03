"""Variáveis e tipos básicos.

Rode com: python 00-sintaxe/variaveis_tipos.py
"""

# --- Variáveis ---------------------------------------------------------
# Em Python você não declara o tipo: ele é descoberto pelo valor.
nome = "Ana"          # str   (texto)
idade = 30            # int   (inteiro)
altura = 1.68         # float (decimal)
estudante = True      # bool  (True ou False)
nada = None           # NoneType (ausência de valor)

print(nome, idade, altura, estudante, nada)

# --- Descobrindo o tipo ------------------------------------------------
print(type(nome), type(idade), type(altura), type(estudante))

# --- Operações com números ---------------------------------------------
print(7 + 2)     # 9    soma
print(7 - 2)     # 5    subtração
print(7 * 2)     # 14   multiplicação
print(7 / 2)     # 3.5  divisão (sempre float)
print(7 // 2)    # 3    divisão inteira
print(7 % 2)     # 1    resto
print(7 ** 2)    # 49   potência

# --- Conversão de tipos ------------------------------------------------
print(int("42") + 1)       # 43
print(float("3.14") * 2)   # 6.28
print(str(100) + " reais") # "100 reais"
print(bool(0), bool(""), bool([]))     # False False False (valores "vazios")
print(bool(1), bool("a"), bool([0]))   # True True True

# --- Atribuição múltipla e troca de valores ---------------------------
a, b = 1, 2
a, b = b, a            # troca sem variável auxiliar
print(a, b)            # 2 1

# --- Operadores de atribuição -----------------------------------------
x = 10
x += 5   # x = x + 5
x *= 2   # x = x * 2
print(x)  # 30

# --- Entrada do usuário (descomente para testar) ----------------------
# resposta = input("Qual seu nome? ")   # sempre devolve str
# print(f"Olá, {resposta}!")
