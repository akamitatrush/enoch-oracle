"""Testes dos sistemas complementares."""
from datetime import date, time

from autoconhecimento_fde.modelos import Entrada
from autoconhecimento_fde.quirologia import calcular as quirologia_calcular
from autoconhecimento_fde.sistemas_extra import (
    arvore_da_vida, celta, chakras, druida, maia, runas, tarot, tibetana,
)


def _entrada():
    return Entrada(nome="Sérgio Henrique da Silva", nascimento=date(1994, 6, 25),
                   hora=time(3, 10))


def test_tarot_eremita():
    r = tarot(_entrada())
    assert r["carta_nascimento"] == "IX — O Eremita"


def test_runas_intervalo():
    r = runas(_entrada())
    assert r["runa_pela_data"] in ("Fehu", "Uruz", "Thurisaz", "Ansuz", "Raidho",
                                   "Kenaz", "Gebo", "Wunjo", "Hagalaz", "Nauthiz",
                                   "Isa", "Jera", "Eihwaz", "Perthro", "Algiz",
                                   "Sowilo", "Tiwaz", "Berkano", "Ehwaz", "Mannaz",
                                   "Laguz", "Ingwaz", "Dagaz", "Othala")


def test_maia_ancora_2012():
    e = Entrada(nome="Âncora", nascimento=date(2012, 12, 21), hora=time(12, 0))
    r = maia(e)
    assert r["kin"] == 160
    assert r["tom"] == 4
    assert r["selo_solar"] == "Ahau"


def test_maia_sergio_intervalo():
    r = maia(_entrada())
    assert 1 <= r["kin"] <= 260
    assert 1 <= r["tom"] <= 13


def test_celta_carvalho():
    r = celta(_entrada())
    assert r["arvore"] == "Carvalho"
    assert r["ogham"] == "Duir"


def test_druida_mesma_arvore():
    assert druida(_entrada())["arvore"] == "Carvalho"


def test_arvore_da_vida_yesod():
    r = arvore_da_vida(_entrada())
    assert r["numero_destino"] == 9
    assert r["sephira_pelo_destino"] == "Yesod — Fundação"


def test_chakras_sete():
    r = chakras(_entrada())
    assert len(r["chakras"]) == 7


def test_tibetana_cao_mewa():
    r = tibetana(_entrada())
    assert r["animal_do_ano"] == "Cão"
    assert 1 <= r["mewa"] <= 9


def test_quirologia_nao_calculavel():
    r = quirologia_calcular()
    assert r["calculavel_por_data"] is False
    assert r["status"] == "nao_calculavel_por_data_de_nascimento"
