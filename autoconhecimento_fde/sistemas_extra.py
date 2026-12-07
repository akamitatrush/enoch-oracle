"""Sistemas complementares determinísticos: I Ching, Tarot, Runas,
Maia (Tzolkin), Celta/Druida, Árvore da Vida, Chakras e Tibetana básica.

Todos usam apenas nome/data/hora. Interpretações são simbólicas.
"""
from __future__ import annotations

from .modelos import Entrada
from .util import dia_juliano

HEXAGRAMAS = [
    "Qian — O Criativo", "Kun — O Receptivo", "Zhun — Dificuldade Inicial",
    "Meng — Insensatez Juvenil", "Xu — Espera", "Song — Conflito",
    "Shi — O Exército", "Bi — União", "Xiao Chu — Pequena Acumulação",
    "Lu — Conduta", "Tai — Paz", "Pi — Estagnação", "Tong Ren — Comunidade",
    "Da You — Grande Possessão", "Qian — Modéstia", "Yu — Entusiasmo",
    "Sui — Seguir", "Gu — Trabalho sobre o Estragado", "Lin — Aproximação",
    "Guan — Contemplação", "Shi He — Morder", "Bi — Graça", "Bo — Desintegração",
    "Fu — Retorno", "Wu Wang — Inocência", "Da Chu — Grande Acumulação",
    "Yi — Nutrição", "Da Guo — Grande Excesso", "Kan — O Abismo",
    "Li — O Aderente", "Xian — Influência", "Heng — Duração",
    "Dun — Retirada", "Da Zhuang — Grande Poder", "Jin — Progresso",
    "Ming Yi — Escurecimento da Luz", "Jia Ren — A Família", "Kui — Oposição",
    "Jian — Obstrução", "Jie — Libertação", "Sun — Diminuição",
    "Yi — Aumento", "Guai — Rompimento", "Gou — Encontro",
    "Cui — Reunião", "Sheng — Ascensão", "Kun — Opressão", "Jing — O Poço",
    "Ge — Revolução", "Ding — O Caldeirão", "Zhen — O Despertar",
    "Gen — Quietude", "Jian — Desenvolvimento Gradual", "Gui Mei — A Donzela",
    "Feng — Abundância", "Lu — O Viajante", "Xun — O Suave",
    "Dui — O Alegre", "Huan — Dispersão", "Jie — Limitação",
    "Zhong Fu — Verdade Interior", "Xiao Guo — Pequeno Excesso",
    "Ji Ji — Após a Conclusão", "Wei Ji — Antes da Conclusão",
]

ARCANOS_MAIORES = [
    "0 — O Louco", "I — O Mago", "II — A Sacerdotisa", "III — A Imperatriz",
    "IV — O Imperador", "V — O Hierofante", "VI — Os Amantes", "VII — O Carro",
    "VIII — A Justiça", "IX — O Eremita", "X — A Roda da Fortuna",
    "XI — A Força", "XII — O Enforcado", "XIII — A Morte",
    "XIV — A Temperança", "XV — O Diabo", "XVI — A Torre",
    "XVII — A Estrela", "XVIII — A Lua", "XIX — O Sol",
    "XX — O Julgamento", "XXI — O Mundo",
]

RUNAS_FUTHARK = [
    "Fehu", "Uruz", "Thurisaz", "Ansuz", "Raidho", "Kenaz", "Gebo", "Wunjo",
    "Hagalaz", "Nauthiz", "Isa", "Jera", "Eihwaz", "Perthro", "Algiz", "Sowilo",
    "Tiwaz", "Berkano", "Ehwaz", "Mannaz", "Laguz", "Ingwaz", "Dagaz", "Othala",
]

SELOS_MAIA = [
    "Imix", "Ik", "Akbal", "Kan", "Chicchan", "Cimi", "Manik", "Lamat",
    "Muluk", "Oc", "Chuen", "Eb", "Ben", "Ix", "Men", "Cib", "Caban",
    "Etznab", "Cauac", "Ahau",
]

ARVORES_CELTAS = [
    ("Bétula", (12, 24), (1, 20)), ("Sorveira", (1, 21), (2, 17)),
    ("Freixo", (2, 18), (3, 17)), ("Amieiro", (3, 18), (4, 14)),
    ("Salgueiro", (4, 15), (5, 12)), ("Espinheiro", (5, 13), (6, 9)),
    ("Carvalho", (6, 10), (7, 7)), ("Azevinho", (7, 8), (8, 4)),
    ("Aveleira", (8, 5), (9, 1)), ("Videira", (9, 2), (9, 29)),
    ("Hera", (9, 30), (10, 27)), ("Caniço", (10, 28), (11, 24)),
    ("Sabugueiro", (11, 25), (12, 23)),
]
OGHAM = {"Bétula": "Beith", "Sorveira": "Luis", "Freixo": "Nion", "Amieiro": "Fearn",
         "Salgueiro": "Saille", "Espinheiro": "Huath", "Carvalho": "Duir",
         "Azevinho": "Tinne", "Aveleira": "Coll", "Videira": "Muin",
         "Hera": "Gort", "Caniço": "Ngetal", "Sabugueiro": "Ruis"}

SEPHIROT = [
    "Kether — Coroa", "Chokmah — Sabedoria", "Binah — Entendimento",
    "Chesed — Misericórdia", "Geburah — Severidade", "Tiphareth — Beleza",
    "Netzach — Vitória", "Hod — Esplendor", "Yesod — Fundação", "Malkuth — Reino",
]
CHAKRAS = [
    ("Raiz / Muladhara", "Terra", "vermelho"),
    ("Sacral / Svadhisthana", "Água", "laranja"),
    ("Plexo Solar / Manipura", "Fogo", "amarelo"),
    ("Coração / Anahata", "Ar", "verde"),
    ("Garganta / Vishuddha", "Éter", "azul"),
    ("Terceiro Olho / Ajna", "Luz", "índigo"),
    ("Coronário / Sahasrara", "Consciência", "violeta"),
]


def i_ching(entrada: Entrada) -> dict:
    """Hexagrama pelo portão do Sol (portão = hexagrama) e sorteio
    determinístico pela data: trigramas a partir de dia/mês/ano."""
    from .desenho_humano import portao_linha
    from .efemeride import posicoes_planetas
    from .util import data_hora_utc
    dt = data_hora_utc(entrada.nascimento, entrada.hora, entrada.fuso_horario)
    sol = posicoes_planetas(dt)["Sol"]
    portao, _ = portao_linha(sol)
    d = entrada.nascimento
    # Sorteio determinístico (método por data, documentado no README):
    superior = (d.day + d.month) % 8
    inferior = (d.year + d.day) % 8
    # Hexagrama do sorteio: combina os trigramas num índice 1–64 pela soma.
    sorteado = ((superior * 8 + inferior) % 64) + 1
    return {
        "sistema": "I Ching (64 hexagramas)",
        "hexagrama_do_sol_portao": {"numero": portao, "nome": HEXAGRAMAS[portao - 1]},
        "hexagrama_pela_data": {"numero": sorteado, "nome": HEXAGRAMAS[sorteado - 1],
                                "trigrama_superior": superior, "trigrama_inferior": inferior},
        "nota": "O hexagrama do Sol usa o mesmo número do portão do Desenho Humano; "
                "o da data é um sorteio determinístico por data, não o método tradicional de mil-folhas/moedas.",
    }


def tarot(entrada: Entrada) -> dict:
    d = entrada.nascimento
    soma = sum(int(c) for c in f"{d.day:02d}{d.month:02d}{d.year}")
    # Carta do nascimento (método Mary Greer): reduz até <=22, mantendo 22=O Louco.
    carta = soma
    while carta > 22:
        carta = sum(int(c) for c in str(carta))
    return {
        "sistema": "Tarot — Arcanos Maiores (carta de nascimento)",
        "carta_nascimento": ARCANOS_MAIORES[carta % 22],
        "soma_data": soma,
        "nota": "Carta calculada pela soma dos dígitos da data; interpretação simbólica.",
    }


def runas(entrada: Entrada) -> dict:
    d = entrada.nascimento
    dia_do_ano = d.timetuple().tm_yday
    idx = (dia_do_ano - 1) % 24
    # Runa do nome: primeira letra do nome -> posição no alfabeto % 24.
    from .util import remover_acentos
    # Só contam letras A–Z: remover_acentos mantém dígitos, e "1" daria
    # uma runa sem sentido. Nome sem letras: não há runa pelo nome.
    letras = [c for c in remover_acentos(entrada.nome) if "A" <= c <= "Z"]
    runa_nome = RUNAS_FUTHARK[(ord(letras[0]) - ord("A")) % 24] if letras else None
    return {
        "sistema": "Runas — Futhark Antigo (24 runas)",
        "runa_pela_data": RUNAS_FUTHARK[idx],
        "runa_pelo_nome": runa_nome,
    }


def maia(entrada: Entrada) -> dict:
    """Tzolkin: âncora verificada 21/12/2012 = Kin 160 (4 Ahau).
    Kin = ((JDN − JDN_âncora) mod 260) + 160 (com ajuste de intervalo)."""
    from datetime import datetime
    dt = datetime(entrada.nascimento.year, entrada.nascimento.month, entrada.nascimento.day, 12, 0)
    jd = dia_juliano(dt)
    jd_ancora = dia_juliano(datetime(2012, 12, 21, 12, 0))
    kin = int(((jd - jd_ancora) % 260) + 160)
    if kin > 260:
        kin -= 260
    tom = ((kin - 1) % 13) + 1
    selo = SELOS_MAIA[(kin - 1) % 20]
    return {
        "sistema": "Astrologia Maia — Tzolkin (Kin / selo solar)",
        "kin": kin, "tom": tom, "selo_solar": selo,
        "assinatura": f"{tom} {selo}",
        "nota": "Âncora: 21/12/2012 = Kin 160 (4 Ahau), consenso da contagem Dreamspell/Long Count.",
    }


def celta(entrada: Entrada) -> dict:
    d = entrada.nascimento
    md = (d.month, d.day)
    nome = None
    for arvore, ini, fim in ARVORES_CELTAS:
        # Intervalos que cruzam o ano (Bétula) são tratados pela ordem da lista.
        if ini <= md <= fim or (ini > fim and (md >= ini or md <= fim)):
            nome = arvore
            break
    return {
        "sistema": "Astrologia Celta — Signos das Árvores",
        "arvore": nome, "ogham": OGHAM.get(nome or ""),
        "nota": "Calendário arbóreo celta tradicional (13 árvores).",
    }


def druida(entrada: Entrada) -> dict:
    c = celta(entrada)
    return {
        "sistema": "Astrologia Druida (básica — árvore + Ogham)",
        "arvore": c["arvore"], "ogham": c["ogham"],
        "nota": "Versão básica: usa o mesmo signo da árvore celta e a letra Ogham correspondente. "
                "A astrologia druida completa varia por tradição e não tem um cálculo único.",
    }


def arvore_da_vida(entrada: Entrada) -> dict:
    from .numerologia import cabalistica
    dest = cabalistica(entrada)["destino"]
    sephira = SEPHIROT[(dest - 1) % 10]
    return {
        "sistema": "Árvore da Vida / Cabala — 10 Sephirot",
        "sephira_pelo_destino": sephira,
        "numero_destino": dest,
        "sephirot": SEPHIROT,
        "nota": "Mapeamento simbólico pelo número do Destino (numerologia cabalística).",
    }


def chakras(entrada: Entrada) -> dict:
    from .numerologia import cabalistica
    dest = cabalistica(entrada)["destino"]
    foco = CHAKRAS[(dest - 1) % 7]
    return {
        "sistema": "Chakras e elementos (foco simbólico)",
        "chakra_foco_pelo_destino": {"nome": foco[0], "elemento": foco[1], "cor": foco[2]},
        "chakras": [{"nome": n, "elemento": e, "cor": c} for n, e, c in CHAKRAS],
        "nota": "Foco simbólico, não diagnóstico: o mapa completo de elementos vem do mapa astrológico.",
    }


def tibetana(entrada: Entrada) -> dict:
    """Astrologia Tibetana básica: animal/elemento do ano (mesmo ciclo
    chinês, ano começa no Losar, ~Fev) + Mewa (número 1–9, fórmula
    tibetana: 9 − ((ano − 1) mod 9) para o ano, aproximado)."""
    from .chines import _ano_bazi, ANIMAIS
    ano = _ano_bazi(entrada.nascimento)
    mewa = 9 - ((ano - 1) % 9)
    # Parkha (trigrama) associado ao Mewa, tabela tradicional simplificada.
    parkha = {1: "Li", 2: "Khon", 3: "Dwa", 4: "Khen", 5: "Kham",
              6: "Gin", 7: "Zin", 8: "Zon", 9: "Li"}[mewa]
    return {
        "sistema": "Astrologia Tibetana (básica)",
        "animal_do_ano": ANIMAIS[(ano - 4) % 12],
        "ano_tibetano_aproximado": ano,
        "mewa": mewa, "parkha": parkha,
        "nota": "Versão básica e aproximada: o ano tibetano exato começa no Losar "
                "(lua nova de Fev) e o Mewa completo usa data/hora exatas.",
    }


def calcular_todas(entrada: Entrada) -> dict:
    return {
        "i_ching": i_ching(entrada),
        "tarot": tarot(entrada),
        "runas": runas(entrada),
        "maia": maia(entrada),
        "celta": celta(entrada),
        "druida": druida(entrada),
        "arvore_da_vida": arvore_da_vida(entrada),
        "chakras": chakras(entrada),
        "tibetana": tibetana(entrada),
    }
