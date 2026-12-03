"""Strings: manipulação de texto.

Rode com: python 00-sintaxe/strings.py
"""

texto = "Python é Legal"

# --- Básico -----------------------------------------------------------
print(len(texto))
print(texto[0], texto[-1])     # primeiro e último caractere
print(texto[0:6])              # "Python"
print(texto[::-1])             # invertida

# --- Métodos comuns ---------------------------------------------------
print(texto.upper())           # MAIÚSCULAS
print(texto.lower())           # minúsculas
print(texto.title())           # Primeira Letra Maiúscula
print("  espaços  ".strip())   # remove espaços das pontas
print(texto.replace("Legal", "Incrível"))
print(texto.startswith("Py"), texto.endswith("al"))
print(texto.find("é"))         # posição, ou -1 se não achar
print(texto.count("o"))

# --- split e join -----------------------------------------------------
palavras = "um dois três".split()        # ['um', 'dois', 'três']
print(palavras)
print("a,b,c".split(","))                # ['a', 'b', 'c']
print("-".join(palavras))                # um-dois-três

# --- f-strings (a forma moderna de formatar) -------------------------
nome, preco = "Café", 12.5
print(f"{nome} custa R$ {preco:.2f}")    # duas casas decimais
print(f"{1234567:,}")                    # 1,234,567
print(f"{0.256:.1%}")                    # 25.6%
print(f"{'oi':>6}|{'oi':<6}|{'oi':^6}|") # alinhamentos
print(f"{nome=}")                        # nome='Café' (ótimo p/ debug)

# --- Strings são imutáveis --------------------------------------------
# texto[0] = "p"   # erro!
novo = "p" + texto[1:]
print(novo)

# --- Verificações -----------------------------------------------------
print("123".isdigit(), "abc".isalpha(), "ab1".isalnum(), "   ".isspace())

# --- Percorrendo ------------------------------------------------------
for c in "abc":
    print(c, ord(c))       # ord: letra -> código
print(chr(97))             # chr: código -> letra

# --- Multilinha e escape ----------------------------------------------
poema = """Linha 1
Linha 2"""
print(poema)
print("Tab:\tLinha nova:\nAspas: \"ok\"")
print(r"raw string: \n não quebra linha")

# --- Expressões regulares (módulo re) ---------------------------------
import re

print(re.findall(r"\d+", "abc 12 def 345"))          # ['12', '345']
print(re.sub(r"\s+", " ", "muito    espaço"))        # 'muito espaço'
