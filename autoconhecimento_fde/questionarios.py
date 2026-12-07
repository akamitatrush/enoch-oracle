"""Questionários de autorrelato: Eneagrama, MBTI e Big Five.

IMPORTANTE: estes NÃO são calculados pela data de nascimento.
São autorrelato: a pessoa responde de 1 a 5 e o código soma.
Nunca apresentem o resultado como derivado do mapa astral/numerológico.
"""
from __future__ import annotations

ENEAGRAMA_TIPOS = {
    1: "1 — O Reformador", 2: "2 — O Ajudante", 3: "3 — O Realizador",
    4: "4 — O Individualista", 5: "5 — O Investigador", 6: "6 — O Leal",
    7: "7 — O Entusiasta", 8: "8 — O Desafiador", 9: "9 — O Pacificador",
}
# 18 afirmações, 2 por tipo, na ordem dos tipos 1..9, 1..9.
ENEAGRAMA_ITENS = [
    "Gosto que as coisas sejam feitas do jeito certo.", "Sinto-me bem ajudando os outros.",
    "Gosto de ser reconhecido pelo que realizo.", "Valorizo ser autêntico e diferente.",
    "Prefiro observar e entender antes de agir.", "Prezo segurança e lealdade.",
    "Gosto de variedade e de novas experiências.", "Gosto de estar no controle da situação.",
    "Evito conflitos e busco harmonia.",
    "Sou exigente comigo e com os outros.", "Percebo facilmente o que os outros precisam.",
    "Foco em metas e resultados.", "Sinto as emoções com intensidade.",
    "Guardo minha energia e meu espaço.", "Penso nos piores cenários para me preparar.",
    "Fico entediado com rotina.", "Defendo quem eu considero injustiçado.",
    "Consigo ver vários lados de uma questão.",
]


def pontuar_eneagrama(respostas: list[int]) -> dict:
    """respostas: 18 valores 1–5, na ordem de ENEAGRAMA_ITENS."""
    if len(respostas) != 18 or any(not 1 <= r <= 5 for r in respostas):
        raise ValueError("eneagrama: são necessárias 18 respostas de 1 a 5")
    pontos = {t: 0 for t in range(1, 10)}
    for i, r in enumerate(respostas):
        pontos[(i % 9) + 1] += r
    tipo = max(pontos, key=pontos.get)
    return {"sistema": "Eneagrama (autorrelato — questionário)",
            "pontos": pontos, "tipo_provavel": ENEAGRAMA_TIPOS[tipo],
            "nota": "Autorrelato, não cálculo por data de nascimento."}


MBTI_DIMENSOES = [
    ("E/I", "Extroversão / Introversão"),
    ("S/N", "Sensação / Intuição"),
    ("T/F", "Pensamento / Sentimento"),
    ("J/P", "Julgamento / Percepção"),
]
# 20 itens, 5 por dimensão; resposta 1–5 (1 = primeiro polo, 5 = segundo polo).
MBTI_ITENS = [
    "Prefiro festas e grupos grandes.", "Confio mais no que é concreto e comprovado.",
    "Decido mais pela lógica do que pelo sentimento.", "Gosto de planos e prazos definidos.",
    "Recarrego energia sozinho.", "Gosto de imaginar possibilidades futuras.",
    "Levo em conta como as pessoas vão se sentir.", "Deixo as opções em aberto.",
    "Falo com facilidade com desconhecidos.", "Presto atenção aos detalhes.",
    "Sou direto mesmo que doa.", "Gosto de rotina e organização.",
    "Prefiro ouvir a falar.", "Confio na intuição.",
    "Busco harmonia nas decisões.", "Sou flexível com mudanças de plano.",
    "Gosto de estar no centro das atenções.", "Prefiro o passo a passo ao panorama geral.",
    "Analiso prós e contras friamente.", "Cumpro listas e checklists.",
]


def pontuar_mbti(respostas: list[int]) -> dict:
    if len(respostas) != 20 or any(not 1 <= r <= 5 for r in respostas):
        raise ValueError("MBTI: são necessárias 20 respostas de 1 a 5")
    letras = ""
    for d in range(4):
        # Os itens são intercalados por dimensão (um item de cada dimensão
        # por ronda, 5 rondas): a dimensão d usa os itens d, d+4, d+8,
        # d+12 e d+16. Antes, blocos de 5 consecutivos misturavam as
        # dimensões e o tipo saía errado (ex.: S/N alto dava ESTJ).
        bloco = [respostas[i] for i in range(d, 20, 4)]
        media = sum(bloco) / 5
        polos = [("E", "I"), ("S", "N"), ("T", "F"), ("J", "P")][d]
        letras += polos[0] if media <= 3 else polos[1]
    return {"sistema": "MBTI (autorrelato — questionário curto)",
            "tipo": letras, "nota": "Versão curta de autorrelato; o MBTI oficial usa instrumento próprio."}


BIG_FIVE_TRAÇOS = ["Abertura", "Conscienciosidade", "Extroversão", "Amabilidade", "Neuroticismo"]
BIG_FIVE_ITENS = [
    "Gosto de ideias novas e abstratas.", "Sou organizado e cumpro prazos.",
    "Sou falante e animado em grupos.", "Sou gentil e cooperativo.",
    "Fico ansioso com facilidade.",
    "Tenho imaginação fértil.", "Sou cuidadoso com detalhes.",
    "Gosto de conhecer pessoas novas.", "Confio nas pessoas.",
    "Fico irritado com facilidade.",
    "Aprecio arte e música.", "Termino o que começo.",
    "Tomo a iniciativa em conversas.", "Perdoo facilmente.",
    "Preocupo-me muito.",
    "Gosto de aprender coisas novas.", "Planejo antes de agir.",
    "Sou entusiasta.", "Coloco os outros em primeiro lugar.",
    "Mudo de humor com frequência.",
]


def pontuar_big_five(respostas: list[int]) -> dict:
    if len(respostas) != 20 or any(not 1 <= r <= 5 for r in respostas):
        raise ValueError("Big Five: são necessárias 20 respostas de 1 a 5")
    pontos = {}
    for t in range(5):
        bloco = [respostas[i] for i in range(t, 20, 5)]
        pontos[BIG_FIVE_TRAÇOS[t]] = round(sum(bloco) / len(bloco), 2)
    return {"sistema": "Big Five (autorrelato — questionário curto)",
            "pontos_medios_1_a_5": pontos,
            "nota": "Autorrelato; não é diagnóstico psicológico."}


def calcular_todas(respostas_eneagrama=None, respostas_mbti=None, respostas_big_five=None) -> dict:
    out = {}
    if respostas_eneagrama is not None:
        out["eneagrama"] = pontuar_eneagrama(respostas_eneagrama)
    if respostas_mbti is not None:
        out["mbti"] = pontuar_mbti(respostas_mbti)
    if respostas_big_five is not None:
        out["big_five"] = pontuar_big_five(respostas_big_five)
    if not out:
        out["aviso"] = ("Eneagrama, MBTI e Big Five são autorrelato: precisam das "
                        "respostas do questionário — não são calculados pela data de nascimento.")
    return out
