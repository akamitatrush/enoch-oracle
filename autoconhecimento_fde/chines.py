"""Astrologia Chinesa: BaZi (Quatro Pilares), zodíaco chinês, Kua / Feng Shui.

Âncoras verificadas (fonte externa, ver README):
- 25/06/1994: ano Jia Xu (Madeira-Cão), mês Geng Wu, dia Ren Wu,
  hora Yin (03:00–05:00) Ren Yin. O pilar do dia é calculado a
  partir dessa âncora: o ciclo de 60 dias repete-se sem interrupção.
- Mês: ramos seguem os termos solares (aprox. 6 Jun–6 Jul = Wu/Cavalo).
"""
from __future__ import annotations

from datetime import date

from .modelos import Entrada

TRONCOS = ["Jia", "Yi", "Bing", "Ding", "Wu", "Ji", "Geng", "Xin", "Ren", "Gui"]
TRONCOS_CN = ["甲", "乙", "丙", "丁", "戊", "己", "庚", "辛", "壬", "癸"]
RAMOS = ["Zi", "Chou", "Yin", "Mao", "Chen", "Si", "Wu", "Wei", "Shen", "You", "Xu", "Hai"]
RAMOS_CN = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]
ANIMAIS = ["Rato", "Boi", "Tigre", "Coelho", "Dragão", "Serpente", "Cavalo",
           "Cabra", "Macaco", "Galo", "Cão", "Porco"]
ELEMENTO_TRONCO = ["Madeira", "Madeira", "Fogo", "Fogo", "Terra", "Terra",
                   "Metal", "Metal", "Água", "Água"]
# Pilares sexagenários em ordem (tronco, ramo), Jia Zi = índice 0.
PILARES = []
for _i in range(60):
    PILARES.append((TRONCOS[_i % 10], RAMOS[_i % 12]))

# Termos solares aproximados (início de cada mês BaZi), em ordem cronológica
# dentro do ano: (mês, dia, ramo). Janeiro (antes de 6 Jan) pertence ao
# mês Zi do ano anterior e é tratado à parte.
TERMOS = [(1, 6, "Chou"), (2, 4, "Yin"), (3, 6, "Mao"), (4, 5, "Chen"),
          (5, 6, "Si"), (6, 6, "Wu"), (7, 7, "Wei"), (8, 8, "Shen"),
          (9, 8, "You"), (10, 8, "Xu"), (11, 7, "Hai"), (12, 7, "Zi")]


def _pilar(idx: int) -> dict:
    tronco, ramo = PILARES[idx % 60]
    return {"tronco": tronco, "ramo": ramo,
            "tronco_cn": TRONCOS_CN[TRONCOS.index(tronco)],
            "ramo_cn": RAMOS_CN[RAMOS.index(ramo)],
            "animal": ANIMAIS[RAMOS.index(ramo)],
            "elemento_tronco": ELEMENTO_TRONCO[TRONCOS.index(tronco)]}


def _ano_bazi(d: date) -> int:
    """Ano BaZi: muda em Li Chun (~4 Fev), não em 1 Jan."""
    return d.year if (d.month, d.day) >= (2, 4) else d.year - 1


def bazi(entrada: Entrada) -> dict:
    d = entrada.nascimento
    ano = _ano_bazi(d)
    # Ano: 1984 = Jia Zi (índice 0). 1994 = índice 10 = Jia Xu.
    idx_ano = (ano - 1984) % 60
    # Mês: ramo pelo termo solar; tronco pela regra dos 5 Tigres.
    idx_mes_ramo = None
    for i, (m, dia, ramo) in enumerate(TERMOS):
        if (d.month, d.day) >= (m, dia):
            idx_mes_ramo = i
    # TERMOS está ordenado Fev..Jan; se a data for antes de 4 Fev, é o mês Chou do ano anterior.
    if idx_mes_ramo is None:
        ramo_mes = "Chou"
        # Tronco do mês Chou: ano anterior, regra dos 5 Tigres.
        tronco_ano_ant = TRONCOS[(idx_ano - 1) % 10]
    else:
        ramo_mes = TERMOS[idx_mes_ramo][2]
        tronco_ano_ant = None
    tronco_ano = TRONCOS[idx_ano % 10]
    # Regra dos 5 Tigres: tronco do mês Yin = f(tronco do ano).
    base_yin = {"Jia": "Bing", "Yi": "Ding", "Bing": "Wu", "Ding": "Ji", "Wu": "Geng",
                "Ji": "Xin", "Geng": "Ren", "Xin": "Gui", "Ren": "Jia", "Gui": "Yi"}
    if tronco_ano_ant is not None:
        tronco_yin = base_yin[tronco_ano_ant]
        # Mês Chou é o 11º mês do ciclo (Yin=0 ... Chou=11).
        idx_tronco_mes = (TRONCOS.index(tronco_yin) + 11) % 10
    else:
        tronco_yin = base_yin[tronco_ano]
        ordem_ramos_mes = ["Yin", "Mao", "Chen", "Si", "Wu", "Wei", "Shen", "You", "Xu", "Hai", "Zi", "Chou"]
        idx_tronco_mes = (TRONCOS.index(tronco_yin) + ordem_ramos_mes.index(ramo_mes)) % 10
    tronco_mes = TRONCOS[idx_tronco_mes]
    # Dia: âncora verificada 25/06/1994 = Ren Wu (índice 18).
    ancora = date(1994, 6, 25)
    idx_dia = (18 + (d - ancora).days) % 60
    pilar_dia = _pilar(idx_dia)
    # Hora: ramo de 2h; tronco pela regra dos 5 Ratos (a partir do tronco do dia).
    hora_pilar = None
    if entrada.hora is not None:
        h = entrada.hora.hour
        idx_ramo_hora = ((h + 1) // 2) % 12  # 23h = Zi
        ramo_hora = RAMOS[idx_ramo_hora]
        base_zi = {"Jia": "Jia", "Yi": "Bing", "Bing": "Wu", "Ding": "Geng", "Wu": "Ren",
                   "Ji": "Jia", "Geng": "Bing", "Xin": "Wu", "Ren": "Geng", "Gui": "Ren"}
        tronco_hora = TRONCOS[(TRONCOS.index(base_zi[pilar_dia["tronco"]]) + idx_ramo_hora) % 10]
        hora_pilar = {"tronco": tronco_hora, "ramo": ramo_hora,
                      "tronco_cn": TRONCOS_CN[TRONCOS.index(tronco_hora)],
                      "ramo_cn": RAMOS_CN[RAMOS.index(ramo_hora)]}
    return {
        "sistema": "BaZi — Quatro Pilares do Destino (Chinês)",
        "ano": _pilar(idx_ano), "mes": {"tronco": tronco_mes, "ramo": ramo_mes,
                                        "tronco_cn": TRONCOS_CN[TRONCOS.index(tronco_mes)],
                                        "ramo_cn": RAMOS_CN[RAMOS.index(ramo_mes)]},
        "dia": pilar_dia, "hora": hora_pilar,
        "mestre_do_dia": pilar_dia["tronco"],
        "elemento_mestre": pilar_dia["elemento_tronco"],
        "zodiaco_chines": {"animal": ANIMAIS[RAMOS.index(_pilar(idx_ano)["ramo"])],
                           "elemento": _pilar(idx_ano)["elemento_tronco"],
                           "polaridade": "Yang" if idx_ano % 2 == 0 else "Yin",
                           "ano": ano},
    }


def kua(entrada: Entrada) -> dict:
    """Número Kua (Feng Shui): ano solar a partir de ~4 Fev.
    Homens: 11 − soma reduzida; mulheres: soma reduzida + 4 (com 5→2 homem / 8 mulher)."""
    ano = _ano_bazi(entrada.nascimento)
    soma = sum(int(c) for c in str(ano))
    while soma > 9:
        soma = sum(int(c) for c in str(soma))
    sexo = entrada.sexo
    if sexo.startswith("f"):
        num = soma + 4
        if num > 9:
            num = sum(int(c) for c in str(num))
        if num == 5:
            num = 8
    else:
        num = 11 - soma
        if num == 10:
            # Anos cuja soma dos dígitos é 1 (ex.: 1900, 2008, 2017):
            # 11 − 1 = 10 não é um número Kua válido; reduz-se a 1.
            num = 1
        if num == 5:
            num = 2
    elementos = {1: "Água", 2: "Terra", 3: "Madeira", 4: "Madeira", 5: "Terra",
                 6: "Metal", 7: "Metal", 8: "Terra", 9: "Fogo"}
    return {"sistema": "Feng Shui — Número Kua", "kua": num,
            "elemento": elementos[num], "sexo_usado": sexo, "ano_bazi": ano}


def calcular_todas(entrada: Entrada) -> dict:
    return {"bazi": bazi(entrada), "kua_feng_shui": kua(entrada)}
