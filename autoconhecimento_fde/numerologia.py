"""Numerologias: Pitagórica, Cabalística (NCT brasileira), Gematria e Tântrica.

Todas são determinísticas e gratuitas. As interpretações são simbólicas.
"""
from __future__ import annotations

from .modelos import Entrada
from .util import reduzir, remover_acentos

VOGAIS = set("AEIOU")

# Pitagórica: A=1 ... I=9, J=1 ... R=9, S=1 ...
PITAGORICA = {}
for _i, _letra in enumerate("ABCDEFGHIJKLMNOPQRSTUVWXYZ"):
    PITAGORICA[_letra] = (_i % 9) + 1

# Cabalística — tabela NCT brasileira (a mesma usada no mapa do Sérgio):
# 1:A,I,Q,J,Y  2:B,K,R  3:C,G,L,S  4:D,M,T  5:E,H,N  6:U,V,W  7:O,Z  8:F,P
# Não há 9; X é excluído; acentos usam a letra-base.
NCT = {
    "A": 1, "I": 1, "Q": 1, "J": 1, "Y": 1,
    "B": 2, "K": 2, "R": 2,
    "C": 3, "G": 3, "L": 3, "S": 3,
    "D": 4, "M": 4, "T": 4,
    "E": 5, "H": 5, "N": 5,
    "U": 6, "V": 6, "W": 6,
    "O": 7, "Z": 7,
    "F": 8, "P": 8,
}
# Gematria / Mispar Hechrechi — transliteração latina -> valor hebraico.
# Tabela documentada no README; é a convenção mais usada em calculadoras
# de gematria para nomes latinos.
GEMATRIA = {
    "A": 1, "B": 2, "C": 20, "D": 4, "E": 5, "F": 80, "G": 3, "H": 8,
    "I": 10, "J": 10, "K": 20, "L": 30, "M": 40, "N": 50, "O": 70,
    "P": 80, "Q": 100, "R": 200, "S": 300, "T": 400, "U": 6, "V": 6,
    "W": 6, "X": 60, "Y": 10, "Z": 7,
}


def _soma_nome(nome: str, tabela: dict, so_vogais=False, so_consoantes=False) -> int:
    total = 0
    for letra in remover_acentos(nome):
        if letra not in tabela:
            continue
        if so_vogais and letra not in VOGAIS:
            continue
        if so_consoantes and letra in VOGAIS:
            continue
        total += tabela[letra]
    return total


def pitagorica(entrada: Entrada) -> dict:
    nome = entrada.nome
    d = entrada.nascimento
    expressao = reduzir(_soma_nome(nome, PITAGORICA))
    motivacao = reduzir(_soma_nome(nome, PITAGORICA, so_vogais=True))
    impressao = reduzir(_soma_nome(nome, PITAGORICA, so_consoantes=True))
    destino = reduzir(d.day + d.month + d.year)
    return {
        "sistema": "Numerologia Pitagórica (tradicional, 1–9)",
        "expressao": expressao, "motivacao": motivacao, "impressao": impressao,
        "destino": destino, "missao": reduzir(expressao + destino),
        "dia_nascimento": reduzir(d.day),
    }


def cabalistica(entrada: Entrada) -> dict:
    """NCT brasileira — inclui o Triângulo da Vida (pirâmide invertida)."""
    nome = entrada.nome
    d = entrada.nascimento
    # Preserva 11/22 em Motivação e Expressão; Impressão sempre reduz a 1–9.
    expressao = reduzir(_soma_nome(nome, NCT), preservar_mestres=True)
    motivacao = reduzir(_soma_nome(nome, NCT, so_vogais=True), preservar_mestres=True)
    impressao = reduzir(_soma_nome(nome, NCT, so_consoantes=True))
    destino = reduzir(d.day + d.month + d.year)
    missao = reduzir(expressao + destino)
    primeira_linha = [NCT[c] for c in remover_acentos(nome) if c in NCT]
    piramide, triplas = piramide_vida(primeira_linha)
    # Nomes sem nenhuma letra da tabela NCT (ex.: só "X", que é excluído):
    # não há pirâmide a calcular — devolve-se o estado explícito em vez
    # de quebrar com IndexError em piramide[-1][0].
    apice = piramide[-1][0] if piramide and piramide[-1] else None
    return {
        "sistema": "Numerologia Cabalística (tabela NCT brasileira)",
        "expressao": expressao, "motivacao": motivacao, "impressao": impressao,
        "destino": destino, "missao": missao,
        "primeira_linha": primeira_linha,
        "piramide": piramide, "apice": apice,
        "sequencias_triplas": triplas,
        "arcano_regente": apice,
        **({"nota": "Nome sem letras da tabela NCT: sem Triângulo da Vida."}
           if not primeira_linha else {}),
    }


def piramide_vida(primeira_linha: list[int]) -> tuple[list[list[int]], list[str]]:
    """Triângulo da Vida: soma pares vizinhos, reduzindo cada soma a 1 dígito,
    até restar um número (ápice). Regista triplas (mesmo número 3x seguidas)."""
    if not primeira_linha:
        return [], []
    linhas = [list(primeira_linha)]
    triplas: list[str] = []
    while len(linhas[-1]) > 1:
        atual = linhas[-1]
        for i in range(len(atual) - 2):
            if atual[i] == atual[i + 1] == atual[i + 2]:
                triplas.append(f"{atual[i]}-{atual[i+1]}-{atual[i+2]} na linha {len(linhas)}")
        proxima = [reduzir(atual[i] + atual[i + 1]) for i in range(len(atual) - 1)]
        linhas.append(proxima)
    return linhas, triplas


def gematria(entrada: Entrada) -> dict:
    nome = entrada.nome
    total = _soma_nome(nome, GEMATRIA)
    return {
        "sistema": "Gematria / Numerologia Judaica (Mispar Hechrechi, transliteração latina)",
        "valor_total": total,
        "valor_reduzido": reduzir(total),
        "por_letra": {c: GEMATRIA[c] for c in remover_acentos(nome) if c in GEMATRIA},
        "nota": "Valores hebraicos por transliteração; não é o nome em alfabeto hebraico.",
    }


def tantrica(entrada: Entrada) -> dict:
    """Numerologia Tântrica (Yogi Bhajan): Alma=dia, Carma=mês, Dom=2 últimos
    dígitos do ano, Destino=soma da data, Caminho=soma de todos os dígitos."""
    d = entrada.nascimento
    return {
        "sistema": "Numerologia Tântrica",
        "alma_numero": reduzir(d.day),
        "carma_numero": reduzir(d.month),
        "dom_numero": reduzir(d.year % 100),
        "destino_numero": reduzir(d.day + d.month + d.year),
        "caminho_numero": reduzir(sum(int(c) for c in f"{d.day:02d}{d.month:02d}{d.year}")),
    }


def calcular_todas(entrada: Entrada) -> dict:
    return {
        "pitagorica": pitagorica(entrada),
        "cabalistica": cabalistica(entrada),
        "gematria": gematria(entrada),
        "tantrica": tantrica(entrada),
    }
