"""Testes de numerologia — valores verificados à mão / no mapa do Sérgio."""
from datetime import date, time

import pytest

from autoconhecimento_fde.modelos import Entrada
from autoconhecimento_fde.numerologia import (
    cabalistica, gematria, piramide_vida, pitagorica, tantrica,
)


def _entrada(nome="Sérgio Henrique da Silva", dia=date(1994, 6, 25)):
    return Entrada(nome=nome, nascimento=dia, hora=time(3, 10))


def test_cabalistica_nome_nascimento():
    # Valores do cálculo NCT feito antes (nome de nascimento, 25/06/1994).
    r = cabalistica(_entrada())
    assert r["expressao"] == 7
    assert r["motivacao"] == 6
    assert r["impressao"] == 1
    assert r["destino"] == 9
    assert r["missao"] == 7


def test_cabalistica_nome_social():
    r = cabalistica(_entrada("Sérgio Hásher"))
    assert r["expressao"] == 6
    assert r["motivacao"] == 1
    assert r["impressao"] == 5
    assert r["destino"] == 9
    assert r["missao"] == 6


def test_piramide_apice_nome_social():
    r = cabalistica(_entrada("Sérgio Hásher"))
    assert r["apice"] == 8
    assert r["sequencias_triplas"] == []


def test_piramide_apice_nome_nascimento():
    r = cabalistica(_entrada())
    assert r["apice"] == 5
    assert any(t.startswith("5-5-5") for t in r["sequencias_triplas"])


def test_piramide_vida_simples():
    linhas, _ = piramide_vida([1, 2, 3])
    assert linhas == [[1, 2, 3], [3, 5], [8]]


def test_pitagorica_basica():
    r = pitagorica(_entrada())
    assert r["destino"] == 9
    assert 1 <= r["expressao"] <= 9


def test_gematria_soma():
    r = gematria(_entrada())
    assert r["valor_total"] == 1324
    assert r["valor_reduzido"] == 1


def test_tantrica():
    r = tantrica(_entrada())
    assert r["alma_numero"] == 7   # dia 25 -> 7
    assert r["carma_numero"] == 6  # junho
    assert r["destino_numero"] == 9
