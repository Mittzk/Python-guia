"""Funções.

Rode com: python 00-sintaxe/funcoes.py
"""


# --- Função básica ----------------------------------------------------
def saudacao(nome):
    """A docstring descreve o que a função faz."""
    return f"Olá, {nome}!"


print(saudacao("Ana"))


# --- Type hints (opcionais, mas muito úteis) -------------------------
def somar(a: int, b: int) -> int:
    return a + b


print(somar(2, 3))


# --- Valores padrão ---------------------------------------------------
def potencia(base, expoente=2):
    return base ** expoente


print(potencia(3))      # 9
print(potencia(3, 3))   # 27


# --- Argumentos nomeados ---------------------------------------------
def apresentar(nome, idade, cidade="Maceió"):
    return f"{nome}, {idade} anos, de {cidade}"


print(apresentar(idade=25, nome="Caio"))   # ordem livre usando o nome


# --- *args e **kwargs -------------------------------------------------
def somar_tudo(*numeros):
    """*args junta argumentos posicionais em uma tupla."""
    return sum(numeros)


print(somar_tudo(1, 2, 3, 4))


def mostrar_dados(**dados):
    """**kwargs junta argumentos nomeados em um dicionário."""
    for chave, valor in dados.items():
        print(f"{chave}: {valor}")


mostrar_dados(nome="Ana", idade=30)


# --- Retornando vários valores (na verdade, uma tupla) ---------------
def min_max(lista):
    return min(lista), max(lista)


menor, maior = min_max([3, 1, 4, 1, 5])
print(menor, maior)


# --- Escopo de variáveis ---------------------------------------------
x = "global"


def teste_escopo():
    x = "local"      # cria uma variável nova, só dentro da função
    return x


print(teste_escopo(), x)


# --- Cuidado: valor padrão mutável ------------------------------------
def errado(item, lista=[]):          # ERRADO: a lista é compartilhada
    lista.append(item)
    return lista


def certo(item, lista=None):         # CERTO
    if lista is None:
        lista = []
    lista.append(item)
    return lista


print(errado(1), errado(2))   # [1, 2] [1, 2]  <- surpresa!
print(certo(1), certo(2))     # [1] [2]


# --- Funções lambda ---------------------------------------------------
dobro = lambda n: n * 2
print(dobro(4))

pessoas = [("Ana", 30), ("Bia", 25), ("Caio", 35)]
print(sorted(pessoas, key=lambda p: p[1]))   # ordena pela idade


# --- Recursão ---------------------------------------------------------
def contagem_regressiva(n):
    if n == 0:             # caso base
        print("Fim!")
        return
    print(n)
    contagem_regressiva(n - 1)


contagem_regressiva(3)


# --- Funções como valores: map, filter --------------------------------
numeros = [1, 2, 3, 4, 5]
print(list(map(lambda n: n * 10, numeros)))        # [10, 20, 30, 40, 50]
print(list(filter(lambda n: n % 2 == 0, numeros))) # [2, 4]
