"""Motor: descobre e regista todos os plugins.

Importar este módulo regista os sistemas no core.REGISTRO.
Para adicionar um sistema novo, basta criar o módulo e acrescentar
uma linha aqui (ver README, 5 passos).
"""
from __future__ import annotations

from . import astrologia, chines, desenho_humano, japones, numerologia, sistemas_extra
from .core import Plugin, registrar
from . import quirologia


def _registar_todos() -> None:
    registrar(Plugin("numerologia_pitagorica", "Numerologia Pitagórica", "0.2.0",
                     "exato", "Tabela pitagórica 1–9", False,
                     lambda e: {"pitagorica": numerologia.pitagorica(e)}))
    registrar(Plugin("numerologia_cabalistica", "Numerologia Cabalística (NCT)", "0.2.0",
                     "exato", "Tabela NCT brasileira; Triângulo da Vida", False,
                     lambda e: {"cabalistica": numerologia.cabalistica(e)}))
    registrar(Plugin("gematria", "Gematria / Numerologia Judaica", "0.2.0",
                     "aproximado", "Mispar Hechrechi por transliteração latina", False,
                     lambda e: {"gematria": numerologia.gematria(e)}))
    registrar(Plugin("numerologia_tantrica", "Numerologia Tântrica", "0.2.0",
                     "exato", "Sistema de Yogi Bhajan (Alma/Carma/Dom/Destino/Caminho)", False,
                     lambda e: {"tantrica": numerologia.tantrica(e)}))
    registrar(Plugin("astrologia_ocidental", "Astrologia Ocidental", "0.2.0",
                     "aproximado", "Efeméride aproximada stdlib; Placidus por AR", True,
                     lambda e: {"ocidental": astrologia.ocidental(e)}))
    registrar(Plugin("astrologia_carmica", "Astrologia Cármica", "0.2.0",
                     "aproximado", "Nodos lunares médios", False,
                     lambda e: {"carmica": astrologia.carmica(e)}))
    registrar(Plugin("astrologia_vedica", "Astrologia Indiana / Védica", "0.2.0",
                     "aproximado", "Ayanamsa Lahiri aproximado; Dasha Vimshottari", False,
                     lambda e: {"vedica": astrologia.vedica(e)}))
    registrar(Plugin("astrologia_egipcia", "Astrologia Egípcia", "0.2.0",
                     "aproximado", "Tabela popular de signos egípcios + decanos", False,
                     lambda e: {"egipcia": astrologia.egipcia(e)}))
    registrar(Plugin("astrologia_helenistica", "Astrologia Helenística", "0.2.0",
                     "aproximado", "Casas de signo inteiro; seita", True,
                     lambda e: {"helenistica": astrologia.helenistica(e)}))
    registrar(Plugin("astrologia_arabe", "Astrologia Árabe (Partes)", "0.2.0",
                     "aproximado", "Parte da Fortuna / do Espírito", True,
                     lambda e: {"arabe": astrologia.arabe(e)}))
    registrar(Plugin("desenho_humano", "Desenho Humano", "0.2.0",
                     "aproximado", "Mandala Rave (Portão 41 a 2° Aquário); Design −88 dias", True,
                     lambda e: {"desenho_humano": desenho_humano.desenho_humano(e)}))
    registrar(Plugin("gene_keys", "Gene Keys", "0.2.0",
                     "aproximado", "Esferas principais a partir dos portões do Desenho Humano", True,
                     lambda e: {"gene_keys": desenho_humano.gene_keys(e)}))
    registrar(Plugin("bazi_chines", "BaZi — Quatro Pilares (Chinês)", "0.2.0",
                     "exato", "Ciclo sexagenário; âncora de dia verificada 25/06/1994 = Ren Wu", False,
                     lambda e: {"bazi": chines.bazi(e)}))
    registrar(Plugin("kua_feng_shui", "Feng Shui — Número Kua", "0.2.0",
                     "exato", "Fórmula do Kua por ano solar", False,
                     lambda e: {"kua": chines.kua(e)}))
    registrar(Plugin("nine_star_ki", "Nine Star Ki (Japonês)", "0.2.0",
                     "exato", "Honmei/Getsumei; ano começa em Risshun (~4 Fev)", False,
                     lambda e: {"nine_star_ki": japones.nine_star_ki(e)}))
    registrar(Plugin("i_ching", "I Ching", "0.2.0",
                     "aproximado", "64 hexagramas (King Wen); portão do Sol + sorteio por data", False,
                     lambda e: {"i_ching": sistemas_extra.i_ching(e)}))
    registrar(Plugin("tarot", "Tarot — Arcanos Maiores", "0.2.0",
                     "exato", "Carta de nascimento pela soma da data (Mary Greer)", False,
                     lambda e: {"tarot": sistemas_extra.tarot(e)}))
    registrar(Plugin("runas", "Runas — Futhark Antigo", "0.2.0",
                     "exato", "24 runas; runa pela data e pelo nome", False,
                     lambda e: {"runas": sistemas_extra.runas(e)}))
    registrar(Plugin("maia", "Astrologia Maia — Tzolkin", "0.2.0",
                     "aproximado", "Âncora 21/12/2012 = Kin 160 (4 Ahau)", False,
                     lambda e: {"maia": sistemas_extra.maia(e)}))
    registrar(Plugin("celta", "Astrologia Celta — Árvores", "0.2.0",
                     "exato", "Calendário arbóreo celta (13 árvores)", False,
                     lambda e: {"celta": sistemas_extra.celta(e)}))
    registrar(Plugin("druida", "Astrologia Druida (básica)", "0.2.0",
                     "aproximado", "Árvore celta + Ogham; tradição variável", False,
                     lambda e: {"druida": sistemas_extra.druida(e)}))
    registrar(Plugin("arvore_da_vida", "Árvore da Vida / Cabala", "0.2.0",
                     "aproximado", "10 Sephirot; mapeamento simbólico pelo Destino", False,
                     lambda e: {"arvore_da_vida": sistemas_extra.arvore_da_vida(e)}))
    registrar(Plugin("chakras", "Chakras e elementos", "0.2.0",
                     "aproximado", "7 chakras; foco simbólico pelo Destino", False,
                     lambda e: {"chakras": sistemas_extra.chakras(e)}))
    registrar(Plugin("tibetana", "Astrologia Tibetana (básica)", "0.2.0",
                     "aproximado", "Animal do ano + Mewa/Parkha (básico)", False,
                     lambda e: {"tibetana": sistemas_extra.tibetana(e)}))
    registrar(Plugin("quirologia", "Quirologia", "0.2.0",
                     "nao_calculavel", "Precisa da mão; não é calculável por data", False,
                     lambda e: quirologia.calcular_todas()))


_registar_todos()

# Reexporta a função principal para uso em Python: calcular_tudo(pessoa).
from .core import calcular_tudo, listar_sistemas  # noqa: E402,F401
