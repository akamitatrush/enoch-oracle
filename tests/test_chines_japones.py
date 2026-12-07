"""Testes de BaZi, Kua e Nine Star Ki — valores verificados em fonte externa."""
from datetime import date, time

from autoconhecimento_fde.chines import bazi, kua
from autoconhecimento_fde.japones import nine_star_ki
from autoconhecimento_fde.modelos import Entrada


def _entrada():
    return Entrada(nome="Sérgio Henrique da Silva", nascimento=date(1994, 6, 25),
                   hora=time(3, 10))


def test_bazi_sergio():
    r = bazi(_entrada())
    assert (r["ano"]["tronco"], r["ano"]["ramo"]) == ("Jia", "Xu")
    assert (r["mes"]["tronco"], r["mes"]["ramo"]) == ("Geng", "Wu")
    assert (r["dia"]["tronco"], r["dia"]["ramo"]) == ("Ren", "Wu")
    assert (r["hora"]["tronco"], r["hora"]["ramo"]) == ("Ren", "Yin")
    assert r["mestre_do_dia"] == "Ren"
    assert r["zodiaco_chines"]["animal"] == "Cão"
    assert r["zodiaco_chines"]["elemento"] == "Madeira"


def test_kua_sergio_masculino():
    r = kua(_entrada())
    assert r["kua"] == 6
    assert r["elemento"] == "Metal"


def test_nine_star_ki_1994():
    r = nine_star_ki(_entrada())
    assert r["estrela_do_ano_honmei"]["numero"] == 6
    assert r["estrela_do_ano_honmei"]["nome"] == "6 Metal Branco"
    assert r["estrela_do_mes_getsumei"]["numero"] == 1
    assert r["zodiaco_japones_ano"] == "Cão"


def test_nine_star_ki_1990():
    # Tabela 1950–2030: 1990 = 1 Água Branca.
    e = Entrada(nome="Teste", nascimento=date(1990, 6, 15), hora=time(12, 0))
    assert nine_star_ki(e)["estrela_do_ano_honmei"]["numero"] == 1
