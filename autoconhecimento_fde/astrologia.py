"""Astrologias: Ocidental, Cármica, Védica, Egípcia, Helenística e Árabe.

Tudo derivado da efeméride aproximada (ver efemeride.py).
Interpretações são simbólicas.
"""
from __future__ import annotations

import math

from .efemeride import ascendente_meio_ceu, casas_placidus, posicoes_planetas
from .modelos import Entrada
from .util import data_hora_utc, norm360, signo_de

ASPECTOS = [
    ("Conjunção", 0, 8), ("Oposição", 180, 8), ("Trígono", 120, 8),
    ("Quadratura", 90, 7), ("Sextil", 60, 6), ("Quincúncio", 150, 3),
]
NAKSHATRAS = [
    "Ashwini", "Bharani", "Krittika", "Rohini", "Mrigashira", "Ardra",
    "Punarvasu", "Pushya", "Ashlesha", "Magha", "Purva Phalguni",
    "Uttara Phalguni", "Hasta", "Chitra", "Swati", "Vishakha",
    "Anuradha", "Jyeshtha", "Mula", "Purva Ashadha", "Uttara Ashadha",
    "Shravana", "Dhanishta", "Shatabhisha", "Purva Bhadrapada",
    "Uttara Bhadrapada", "Revati",
]
DASHA_SENHORES = ["Ketu", "Vênus", "Sol", "Lua", "Marte", "Rahu", "Júpiter", "Saturno", "Mercúrio"]
DASHA_ANOS = [7, 20, 6, 10, 7, 18, 16, 19, 17]
NAKSHATRA_SENHOR = [
    "Ketu", "Vênus", "Sol", "Lua", "Marte", "Rahu", "Júpiter", "Saturno", "Mercúrio",
] * 3  # 27 nakshatras, ciclo de 9 senhores


def ayanamsa_lahiri(ano: float) -> float:
    """Ayanamsa Lahiri aproximado: ~23,85° em 2000, ~50,3\"/ano."""
    return 23.853 + (ano - 2000.0) * 0.01397


def ocidental(entrada: Entrada) -> dict:
    dt = data_hora_utc(entrada.nascimento, entrada.hora, entrada.fuso_horario)
    pos = posicoes_planetas(dt)
    asc, mc = ascendente_meio_ceu(dt, entrada.latitude, entrada.longitude)
    casas = casas_placidus(dt, entrada.latitude, entrada.longitude)
    planetas = {}
    for nome, lon in pos.items():
        signo, grau = signo_de(lon)
        # Casa do planeta (Placidus aproximado): encontra o intervalo de cúspides.
        casa = _casa_de(lon, casas)
        planetas[nome] = {"longitude": round(lon, 2), "signo": signo, "grau": round(grau, 2), "casa": casa}
    aspectos = _aspectos(pos)
    return {
        "sistema": "Astrologia Ocidental (trópico, Placidus aproximado)",
        "ascendente": {"longitude": round(asc, 2), "signo": signo_de(asc)[0]},
        "meio_do_ceu": {"longitude": round(mc, 2), "signo": signo_de(mc)[0]},
        "casas_placidus": [round(c, 2) for c in casas],
        "planetas": planetas,
        "aspectos": aspectos,
        "precisao": "aproximada — ver efemeride.py",
    }


def _casa_de(lon: float, casas: list[float]) -> int:
    for i in range(12):
        inicio, fim = casas[i], casas[(i + 1) % 12]
        arco = norm360(fim - inicio)
        if norm360(lon - inicio) < arco:
            return i + 1
    return 1


def _aspectos(pos: dict[str, float]) -> list[dict]:
    nomes = [n for n in pos if n not in ("Nodo Sul",)]
    out = []
    for i, a in enumerate(nomes):
        for b in nomes[i + 1:]:
            diff = abs(norm360(pos[a] - pos[b]))
            diff = min(diff, 360 - diff)
            for nome_asp, exato, orbe in ASPECTOS:
                if abs(diff - exato) <= orbe:
                    out.append({"a": a, "b": b, "aspecto": nome_asp, "orbe": round(abs(diff - exato), 2)})
    return out


def carmica(entrada: Entrada) -> dict:
    dt = data_hora_utc(entrada.nascimento, entrada.hora, entrada.fuso_horario)
    pos = posicoes_planetas(dt)
    nn, ns = pos["Nodo Norte"], pos["Nodo Sul"]
    return {
        "sistema": "Astrologia Cármica (nodos lunares, derivada do mapa ocidental)",
        "nodo_norte_rahu": {"longitude": round(nn, 2), "signo": signo_de(nn)[0]},
        "nodo_sul_ketu": {"longitude": round(ns, 2), "signo": signo_de(ns)[0]},
        "nota": "Nodo Norte = direção de crescimento (simbolicamente); Nodo Sul = padrões passados (simbolicamente).",
    }


def vedica(entrada: Entrada) -> dict:
    dt = data_hora_utc(entrada.nascimento, entrada.hora, entrada.fuso_horario)
    pos = posicoes_planetas(dt)
    ano = entrada.nascimento.year + (entrada.nascimento.timetuple().tm_yday / 365.25)
    aya = ayanamsa_lahiri(ano)
    sideral = {k: norm360(v - aya) for k, v in pos.items()}
    lua_sid = sideral["Lua"]
    nak_idx = int(lua_sid // (360 / 27))
    nakshatra = NAKSHATRAS[nak_idx]
    senhor = NAKSHATRA_SENHOR[nak_idx]
    # Dasha Vimshottari: fração restante do nakshatra no nascimento.
    resto = 1.0 - ((lua_sid % (360 / 27)) / (360 / 27))
    idx_senhor = DASHA_SENHORES.index(senhor)
    anos_restantes = resto * DASHA_ANOS[idx_senhor]
    sequencia = []
    idx, anos = idx_senhor, anos_restantes
    idade = 0.0
    for _ in range(9):
        sequencia.append({"senhor": DASHA_SENHORES[idx], "inicio_idade": round(idade, 1),
                          "duracao_anos": round(anos, 1)})
        idade += anos
        idx = (idx + 1) % 9
        anos = DASHA_ANOS[idx]
    return {
        "sistema": "Astrologia Indiana / Védica (sideral, Ayanamsa Lahiri aproximado)",
        "ayanamsa_graus": round(aya, 2),
        "planetas_siderais": {k: {"longitude": round(v, 2), "signo": signo_de(v)[0]} for k, v in sideral.items()},
        "lua_nakshatra": nakshatra,
        "nakshatra_senhor": senhor,
        "dasha_vimshottari": sequencia,
    }


# Signos egípcios populares por data (tabela tradicional divulgada;
# não é o zodíaco do Egito Antigo histórico — ver README).
EGIPCIOS = [
    ("Nilo", [(1, 1), (1, 7)], [(6, 19), (6, 28)], [(9, 1), (9, 7)], [(11, 18), (11, 26)]),
    ("Amun-Ra", [(1, 8), (1, 21)], [(2, 1), (2, 11)]),
    ("Mut", [(1, 22), (1, 31)], [(9, 8), (9, 13)]),
    ("Geb", [(2, 12), (2, 29)], [(8, 20), (8, 31)]),
    ("Osíris", [(3, 1), (3, 10)], [(11, 27), (12, 18)]),
    ("Ísis", [(3, 11), (3, 31)], [(10, 18), (10, 29)], [(12, 19), (12, 31)]),
    ("Thoth", [(4, 1), (4, 19)], [(11, 8), (11, 17)]),
    ("Hórus", [(4, 20), (5, 7)], [(8, 12), (8, 19)]),
    ("Anúbis", [(5, 8), (5, 27)], [(6, 29), (7, 13)]),
    ("Seth", [(5, 28), (6, 18)], [(9, 28), (10, 2)]),
    ("Bastet", [(7, 14), (7, 28)], [(9, 23), (9, 27)], [(10, 3), (10, 17)]),
    ("Sekhmet", [(7, 29), (8, 11)], [(10, 30), (11, 7)]),
]


def egipcia(entrada: Entrada) -> dict:
    d = entrada.nascimento
    md = (d.month, d.day)
    signo = None
    for nome, *intervalos in EGIPCIOS:
        for ini, fim in intervalos:
            if ini <= md <= fim:
                signo = nome
                break
        if signo:
            break
    dt = data_hora_utc(d, entrada.hora, entrada.fuso_horario)
    sol = posicoes_planetas(dt)["Sol"]
    decano = int(sol // 10) + 1  # 36 decanos de 10°
    return {
        "sistema": "Astrologia Egípcia (signos populares por data + decano solar)",
        "signo_egipcio": signo or "fora da tabela",
        "decano_solar": decano,
        "sol_longitude": round(sol, 2),
        "nota": "Tabela popular moderna; o Egito Antigo usava decanos, não este zodíaco por data.",
    }


DOMICILIO = {"Sol": "Leão", "Lua": "Câncer", "Mercúrio": "Gêmeos", "Vênus": "Touro",
             "Marte": "Áries", "Júpiter": "Sagitário", "Saturno": "Capricórnio"}


def helenistica(entrada: Entrada) -> dict:
    dt = data_hora_utc(entrada.nascimento, entrada.hora, entrada.fuso_horario)
    pos = posicoes_planetas(dt)
    asc, _ = ascendente_meio_ceu(dt, entrada.latitude, entrada.longitude)
    # Casas de signo inteiro: casa 1 = signo do Ascendente, etc.
    from .util import SIGNOS
    idx0 = int(norm360(asc) // 30)
    casas_inteiras = [SIGNOS[(idx0 + i) % 12] for i in range(12)]
    sol = pos["Sol"]
    # Seita: dia se o Sol está acima do horizonte (entre ASC e DSC, pelo MC).
    dia = _sol_acima(dt, entrada.latitude, entrada.longitude, sol)
    return {
        "sistema": "Astrologia Helenística (casas de signo inteiro, seita)",
        "seita": "diurna" if dia else "noturna",
        "casas_signo_inteiro": casas_inteiras,
        "domicilios": {p: signo_de(pos[p])[0] == dom for p, dom in DOMICILIO.items() if p in pos},
        "nota": "Casas de signo inteiro: a casa 1 é o signo inteiro do Ascendente.",
    }


def _sol_acima(dt, lat, lon, sol_lon) -> bool:
    """Sol acima do horizonte? Calcula a altitude do Sol (declinação +
    ângulo horário a partir do tempo sideral local). Altitude > 0 = dia."""
    import math
    from .efemeride import OBLIQUIDADE
    from .util import tempo_sideral_gm
    eps = math.radians(OBLIQUIDADE)
    lam = math.radians(sol_lon)
    dec = math.asin(math.sin(eps) * math.sin(lam))
    # Ascensão reta do Sol.
    ra = math.atan2(math.sin(lam) * math.cos(eps), math.cos(lam))
    lst = math.radians(norm360(tempo_sideral_gm(dt) + lon))
    h = lst - ra  # ângulo horário
    phi = math.radians(lat)
    alt = math.asin(math.sin(phi) * math.sin(dec) + math.cos(phi) * math.cos(dec) * math.cos(h))
    return alt > 0


def arabe(entrada: Entrada) -> dict:
    """Partes Árabes: Parte da Fortuna = ASC + Lua − Sol (nascimento diurno);
    à noite, ASC + Sol − Lua. Parte do Espírito é o inverso."""
    dt = data_hora_utc(entrada.nascimento, entrada.hora, entrada.fuso_horario)
    pos = posicoes_planetas(dt)
    asc, _ = ascendente_meio_ceu(dt, entrada.latitude, entrada.longitude)
    dia = _sol_acima(dt, entrada.latitude, entrada.longitude, pos["Sol"])
    if dia:
        fortuna = norm360(asc + pos["Lua"] - pos["Sol"])
        espirito = norm360(asc + pos["Sol"] - pos["Lua"])
    else:
        fortuna = norm360(asc + pos["Sol"] - pos["Lua"])
        espirito = norm360(asc + pos["Lua"] - pos["Sol"])
    return {
        "sistema": "Astrologia Árabe (Partes / Lotes)",
        "seita": "diurna" if dia else "noturna",
        "parte_da_fortuna": {"longitude": round(fortuna, 2), "signo": signo_de(fortuna)[0]},
        "parte_do_espirito": {"longitude": round(espirito, 2), "signo": signo_de(espirito)[0]},
    }


def calcular_todas(entrada: Entrada) -> dict:
    return {
        "ocidental": ocidental(entrada),
        "carmica": carmica(entrada),
        "vedica": vedica(entrada),
        "egipcia": egipcia(entrada),
        "helenistica": helenistica(entrada),
        "arabe": arabe(entrada),
    }
