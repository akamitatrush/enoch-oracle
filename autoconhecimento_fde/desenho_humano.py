"""Desenho Humano (Human Design) e Gene Keys — versão básica documentada.

Âncora verificada: o Portão 41 começa a 2°00' de Aquário (302°),
cada portão tem 5,625° (360/64), cada linha 0,9375°.
Ordem do Mandala Rave (não numérica), a partir do Portão 41.
O Sol do Design é calculado ~88 dias antes do nascimento (o Sol
anda ~88° nesse período) — aproximação padrão dos calculadores
gratuitos; a hora exata de nascimento é essencial e pequenas
diferenças de efeméride podem mudar a linha.

Tipo: determinado pelos centros definidos via canais completos,
usando os portões de todos os planetas (Personalidade + Design).
É uma aproximação: o cálculo oficial usa efeméride profissional
e a data exata do Design (88° antes do Sol natal, não 88 dias).
"""
from __future__ import annotations

from datetime import timedelta

from .efemeride import posicoes_planetas
from .modelos import Entrada
from .util import data_hora_utc, norm360

ORDEM_PORTAS = [
    41, 19, 13, 49, 30, 55, 37, 63, 22, 36, 25, 17, 21, 51, 42, 3,
    27, 24, 2, 23, 8, 20, 16, 35, 45, 12, 15, 52, 39, 53, 62, 56,
    31, 33, 7, 4, 29, 59, 40, 64, 47, 6, 46, 18, 48, 57, 32, 50,
    28, 44, 1, 43, 14, 34, 9, 5, 26, 11, 10, 58, 38, 54, 61, 60,
]
INICIO_RODA = 302.0  # 2° Aquário

CENTRO_POR_PORTAO = {}
for _p in (61, 63, 64):
    CENTRO_POR_PORTAO[_p] = "Cabeça"
for _p in (4, 11, 17, 24, 43, 47):
    CENTRO_POR_PORTAO[_p] = "Ajna"
for _p in (8, 12, 16, 20, 23, 31, 33, 35, 45, 56, 62):
    CENTRO_POR_PORTAO[_p] = "Garganta"
for _p in (1, 2, 7, 10, 13, 15, 25, 46):
    CENTRO_POR_PORTAO[_p] = "Centro G"
for _p in (21, 26, 40, 51):
    CENTRO_POR_PORTAO[_p] = "Coração/Ego"
for _p in (3, 5, 9, 14, 27, 29, 34, 42, 59):
    CENTRO_POR_PORTAO[_p] = "Sacral"
for _p in (18, 28, 32, 44, 48, 50, 57):
    CENTRO_POR_PORTAO[_p] = "Baço"
for _p in (6, 22, 30, 36, 37, 49, 55):
    CENTRO_POR_PORTAO[_p] = "Plexo Solar"
for _p in (19, 38, 39, 41, 52, 53, 54, 58, 60):
    CENTRO_POR_PORTAO[_p] = "Raiz"

# Canais (pares de portões). Lista dos 36 canais clássicos.
# Normalizados como pares não ordenados: (64, 47) e (47, 64) são o mesmo
# canal, e (35, 36) aparecia duas vezes na lista original. A lista
# original tinha só 34 canais únicos: faltavam (10, 57) e (20, 34) —
# sem eles, uma pessoa com esses portões ativos perdia um centro
# definido (e o tipo podia sair errado, ex.: Manifesting Generator
# classificado como Generator quando o Sacral só se ligava à Garganta
# pelo canal 20–34).
_CANAIS_BRUTOS = [
    (64, 47), (61, 24), (63, 4), (17, 62), (43, 23), (11, 56),
    (35, 36), (12, 22), (45, 21), (35, 36), (8, 1), (20, 10),
    (16, 48), (20, 57), (31, 7), (33, 13), (15, 5), (2, 14),
    (46, 29), (25, 51), (26, 44), (40, 37), (59, 6), (27, 50),
    (42, 53), (3, 60), (9, 52), (34, 57), (34, 10), (32, 54),
    (28, 38), (18, 58), (39, 55), (41, 30), (19, 49), (47, 64),
    (10, 57), (20, 34),
]
CANAIS = list(dict.fromkeys(tuple(sorted(c)) for c in _CANAIS_BRUTOS))

ESTRATEGIA = {
    "Manifestor": "Informar antes de agir",
    "Generator": "Responder e esperar",
    "Manifesting Generator": "Responder e informar",
    "Projector": "Esperar o convite / reconhecimento",
    "Reflector": "Esperar um ciclo lunar (28 dias)",
}


def portao_linha(longitude: float) -> tuple[int, int]:
    """Portão e linha (1–6) para uma longitude eclíptica."""
    desloc = norm360(longitude - INICIO_RODA)
    idx = int(desloc // 5.625)
    resto = desloc - idx * 5.625
    linha = int(resto // 0.9375) + 1
    return ORDEM_PORTAS[idx], min(linha, 6)


def _portoes(dt_utc, ) -> dict[str, tuple[int, int]]:
    pos = posicoes_planetas(dt_utc)
    return {nome: portao_linha(lon) for nome, lon in pos.items()}


def _centros_definidos(portoes_ativos: set[int]) -> set[str]:
    definidos: set[str] = set()
    for a, b in CANAIS:
        if a in portoes_ativos and b in portoes_ativos:
            definidos.add(CENTRO_POR_PORTAO[a])
            definidos.add(CENTRO_POR_PORTAO[b])
    return definidos


def desenho_humano(entrada: Entrada) -> dict:
    dt = data_hora_utc(entrada.nascimento, entrada.hora, entrada.fuso_horario)
    dt_design = dt - timedelta(days=88)
    pers = _portoes(dt)
    design = _portoes(dt_design)
    ativos = {g for g, _ in pers.values()} | {g for g, _ in design.values()}
    centros = _centros_definidos(ativos)
    motores = {"Sacral", "Raiz", "Plexo Solar", "Coração/Ego"}
    sacral_def = "Sacral" in centros
    # Manifestor: um motor ligado à Garganta por canal completo.
    manifestor = False
    for a, b in CANAIS:
        if a in ativos and b in ativos:
            ca, cb = CENTRO_POR_PORTAO[a], CENTRO_POR_PORTAO[b]
            if ("Garganta" in (ca, cb)) and (motores & {ca, cb}):
                manifestor = True
    if not centros:
        tipo = "Reflector"
    elif sacral_def:
        tipo = "Manifesting Generator" if manifestor else "Generator"
    elif manifestor:
        tipo = "Manifestor"
    else:
        tipo = "Projector"
    sol_pers_linha = pers["Sol"][1]
    sol_design_linha = design["Sol"][1]
    perfil = f"{sol_pers_linha}/{sol_design_linha}"
    # Terra = Sol + 180°, nas longitudes reais (não a partir do portão).
    from .efemeride import posicoes_planetas as _pos
    sol_lon = _pos(dt)["Sol"]
    sol_design_lon = _pos(dt_design)["Sol"]
    terra_p = portao_linha(norm360(sol_lon + 180.0))
    terra_d = portao_linha(norm360(sol_design_lon + 180.0))
    return {
        "sistema": "Desenho Humano / Human Design (básico, aproximado)",
        "tipo": tipo,
        "estrategia": ESTRATEGIA[tipo],
        "perfil": perfil,
        "sol_personalidade": {"portao": pers["Sol"][0], "linha": pers["Sol"][1]},
        "terra_personalidade": {"portao": terra_p[0], "linha": terra_p[1]},
        "sol_design": {"portao": design["Sol"][0], "linha": design["Sol"][1]},
        "terra_design": {"portao": terra_d[0], "linha": terra_d[1]},
        "centros_definidos": sorted(centros),
        "portoes_personalidade": {k: {"portao": v[0], "linha": v[1]} for k, v in pers.items()},
        "portoes_design": {k: {"portao": v[0], "linha": v[1]} for k, v in design.items()},
        "nota": "Tipo/perfil aproximados: usam efeméride aproximada e Design = nascimento −88 dias. "
                "A hora exata é essencial; confiram com um calculador profissional antes de usar como identidade.",
    }


def gene_keys(entrada: Entrada) -> dict:
    """Gene Keys: as esferas principais usam os mesmos portões do Desenho Humano.
    Obra da Vida = Sol da Personalidade; Evolução = Terra da Personalidade;
    Radiância = Sol do Design; Propósito = Terra do Design.
    """
    hd = desenho_humano(entrada)
    # Terra: oposta ao Sol em cada lado — recalcula a partir das longitudes.
    from .efemeride import posicoes_planetas
    dt = data_hora_utc(entrada.nascimento, entrada.hora, entrada.fuso_horario)
    sol = posicoes_planetas(dt)["Sol"]
    sol_design = posicoes_planetas(dt - timedelta(days=88))["Sol"]
    terra_p, _ = portao_linha(norm360(sol + 180.0))
    terra_d, _ = portao_linha(norm360(sol_design + 180.0))
    return {
        "sistema": "Gene Keys (esferas principais, mesmos portões do Desenho Humano)",
        "obra_da_vida_gene_key": hd["sol_personalidade"]["portao"],
        "evolucao_gene_key": terra_p,
        "radiancia_gene_key": hd["sol_design"]["portao"],
        "proposito_gene_key": terra_d,
        "nota": "Cada Gene Key corresponde ao hexagrama/portão de mesmo número. "
                "As esferas completas (Vênus, Marte etc.) são uma extensão; aqui vão as 4 principais.",
    }


def calcular_todas(entrada: Entrada) -> dict:
    return {"desenho_humano": desenho_humano(entrada), "gene_keys": gene_keys(entrada)}
