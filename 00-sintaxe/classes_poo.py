"""Classes e Programação Orientada a Objetos.

Rode com: python 00-sintaxe/classes_poo.py
"""


# --- Classe básica ----------------------------------------------------
class Pessoa:
    especie = "humano"          # atributo de classe (compartilhado)

    def __init__(self, nome, idade):    # construtor
        self.nome = nome                # atributos de instância
        self.idade = idade

    def apresentar(self):               # método
        return f"Oi, eu sou {self.nome} e tenho {self.idade} anos."

    def fazer_aniversario(self):
        self.idade += 1

    def __str__(self):                  # como o objeto aparece no print()
        return f"Pessoa({self.nome}, {self.idade})"

    def __repr__(self):                 # como aparece no console/debug
        return f"Pessoa(nome={self.nome!r}, idade={self.idade!r})"


ana = Pessoa("Ana", 30)
print(ana.apresentar())
ana.fazer_aniversario()
print(ana, repr(ana))


# --- Herança ----------------------------------------------------------
class Estudante(Pessoa):
    def __init__(self, nome, idade, curso):
        super().__init__(nome, idade)   # chama o construtor da classe mãe
        self.curso = curso

    def apresentar(self):               # sobrescreve o método da mãe
        base = super().apresentar()
        return f"{base} Estudo {self.curso}."


caio = Estudante("Caio", 22, "Computação")
print(caio.apresentar())
print(isinstance(caio, Pessoa))         # True


# --- Encapsulamento por convenção ------------------------------------
class ContaBancaria:
    def __init__(self, saldo_inicial=0):
        self._saldo = saldo_inicial     # "_" = uso interno, por convenção

    @property
    def saldo(self):                    # lê como atributo: conta.saldo
        return self._saldo

    def depositar(self, valor):
        if valor <= 0:
            raise ValueError("Valor deve ser positivo")
        self._saldo += valor

    def sacar(self, valor):
        if valor > self._saldo:
            raise ValueError("Saldo insuficiente")
        self._saldo -= valor


conta = ContaBancaria(100)
conta.depositar(50)
conta.sacar(30)
print(conta.saldo)    # 120


# --- Métodos especiais (dunder) --------------------------------------
class Vetor:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __add__(self, outro):            # permite v1 + v2
        return Vetor(self.x + outro.x, self.y + outro.y)

    def __eq__(self, outro):             # permite v1 == v2
        return self.x == outro.x and self.y == outro.y

    def __len__(self):                   # permite len(v)
        return 2

    def __repr__(self):
        return f"Vetor({self.x}, {self.y})"


print(Vetor(1, 2) + Vetor(3, 4))        # Vetor(4, 6)
print(Vetor(1, 2) == Vetor(1, 2))       # True


# --- Métodos estáticos e de classe -----------------------------------
class Matematica:
    @staticmethod
    def eh_par(n):                       # não usa self nem cls
        return n % 2 == 0

    @classmethod
    def criar(cls):                      # recebe a própria classe
        return cls()


print(Matematica.eh_par(4))


# --- dataclass: classe de dados sem boilerplate ----------------------
from dataclasses import dataclass


@dataclass
class Produto:
    nome: str
    preco: float
    estoque: int = 0


p = Produto("Caneta", 2.5)
print(p)                                 # Produto(nome='Caneta', preco=2.5, estoque=0)
print(p == Produto("Caneta", 2.5))       # True
