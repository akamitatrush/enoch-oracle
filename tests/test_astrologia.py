"""Testes de astrologia — efeméride aproximada, tolerâncias largas."""
from datetime import date, time

from autoconhecimento_fde.astrologia import (
    arabe, carmica, egipcia, helenistica, ocidental, vedica,
)
from autoconhecimento_fde.efemeride import casas_placidus
from autoconhecimento_fde.modelos import Entrada
from autoconhecimento_fde.util import signo_de


def _entrada():
    return Entrada(nome="Sérgio Henrique da Silva", nascimento=date(1994, 6, 25),
                   hora=time(3, 10), latitude=-23.5505, longitude=-46.6333)


def test_sol_em_cancer():
    r = ocidental(_entrada())
    assert r["planetas"]["Sol"]["signo"] == "Câncer"
    assert 90 <= r["planetas"]["Sol"]["longitude"] <= 97


def test_ascendente_touro_e_mc_aquario():
    r = ocidental(_entrada())
    assert r["ascendente"]["signo"] == "Touro"
    assert r["meio_do_ceu"]["signo"] == "Aquário"


def test_casas_monotonicas():
    from datetime import datetime
    casas = casas_placidus(datetime(1994, 6, 25, 6, 10), -23.5505, -46.6333)
    assert len(casas) == 12
    diffs = [((casas[(i + 1) % 12] - casas[i]) % 360) for i in range(12)]
    assert all(0 < d < 180 for d in diffs)


def test_carmica_nodos_opostos():
    r = carmica(_entrada())
    nn = r["nodo_norte_rahu"]["longitude"]
    ns = r["nodo_sul_ketu"]["longitude"]
    assert abs(((ns - nn) % 360) - 180) < 0.01


def test_vedica_sol_gemeos_e_nakshatra():
    r = vedica(_entrada())
    assert r["planetas_siderais"]["Sol"]["signo"] == "Gêmeos"
    assert r["lua_nakshatra"] == "Uttara Ashadha"
    assert r["dasha_vimshottari"][0]["senhor"] == "Sol"


def test_egipcia_nilo_em_junho():
    r = egipcia(_entrada())
    assert r["signo_egipcio"] == "Nilo"
    assert 1 <= r["decano_solar"] <= 36


def test_helenistica_noturna_e_signo_inteiro():
    r = helenistica(_entrada())
    assert r["seita"] == "noturna"  # 03:10, Sol abaixo do horizonte
    assert len(r["casas_signo_inteiro"]) == 12
    assert r["casas_signo_inteiro"][0] == "Touro"


def test_arabe_parte_da_fortuna_noturna():
    r = arabe(_entrada())
    assert r["seita"] == "noturna"
    assert r["parte_da_fortuna"]["signo"] == "Libra"
