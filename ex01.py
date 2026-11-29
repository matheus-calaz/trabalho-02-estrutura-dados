# Matheus Augusto Muller Calazans - RA 129678

from __future__ import annotations
from dataclasses import dataclass
from copy import deepcopy
from typing import Any


@dataclass
class item:
    chave: int
    valor: Any = None


class no:
    def __init__(self, dado: item):
        self.esq: no | None = None
        self.dir: no | None = None
        self.dado: item = dado


class arvore:
    def __init__(self):
        self.raiz: no | None = None

    def vazia(self) -> bool:
        return self.raiz is None

    def insere(self, x: item) -> None:
        self.raiz = self.insere_no(self.raiz, x)

    def insere_no(self, n: no | None, x: item) -> no:
        if n is None:
            n = no(deepcopy(x))
        elif x.chave > n.dado.chave:
            n.dir = self.insere_no(n.dir, x)
        elif x.chave < n.dado.chave:
            n.esq = self.insere_no(n.esq, x)
        return n

    def busca(self, ch: int) -> item | None:
        no_encontrado = self.busca_no(self.raiz, ch)
        if no_encontrado is not None:
            return no_encontrado.dado
        return None

    def busca_no(self, n: no | None, chave: int) -> no | None:
        if n is None:
            return None
        elif chave > n.dado.chave:
            return self.busca_no(n.dir, chave)
        elif chave < n.dado.chave:
            return self.busca_no(n.esq, chave)
        else:
            return n


def conta_nos(n: no | None) -> int:
    if n is None:
        return 0
    return 1 + conta_nos(n.esq) + conta_nos(n.dir)


def diferenca_nos_subarvores(abb: arvore) -> int:
    if abb.vazia() or abb.raiz is None:
        return 0
    qtd_esquerda = conta_nos(abb.raiz.esq)
    qtd_direita = conta_nos(abb.raiz.dir)
    return qtd_esquerda - qtd_direita


if __name__ == "__main__":
    abb = arvore()
    for chave in [10, 5, 3, 7, 15]:
        abb.insere(item(chave))

    # Subárvore esquerda: {5, 3, 7} (3 nós) | Subárvore direita: {15} (1 nó)
    print("Diferença (esquerda - direita):", diferenca_nos_subarvores(abb))