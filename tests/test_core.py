"""Testes do core: Pessoa, registry, erro de hora ausente, calcular_tudo."""
from datetime import date, time

import pytest

from autoconhecimento_fde import Pessoa, calcular_tudo, listar_sistemas
from autoconhecimento_fde.core import REGISTRO


def _pessoa(hora=time(3, 10)):
    return Pessoa(nome="Sérgio Henrique da Silva", nascimento=date(1994, 6, 25),
                  hora=hora, timezone="America/Sao_Paulo",
                  latitude=-23.5505, longitude=-46.6333,
                  cidade="São Paulo", pais="Brasil")


def test_registry_tem_todos_os_plugins():
    assert len(REGISTRO) >= 20
    for chave in ("numerologia_cabalistica", "astrologia_ocidental",
                  "desenho_humano", "bazi_chines", "nine_star_ki",
                  "i_ching", "maia", "quirologia"):
        assert chave in REGISTRO


def test_listar_sistemas_tem_metadados():
    for s in listar_sistemas():
        assert s["nome"] and s["precisao"] in ("exato", "aproximado", "nao_calculavel")
        assert isinstance(s["requer_hora_exata"], bool)


def test_calcular_tudo_devolve_todos():
    r = calcular_tudo(_pessoa())
    assert len(r["sistemas"]) == len(REGISTRO)
    assert r["pessoa"]["nome"] == "Sérgio Henrique da Silva"
    assert "não preveem emprego" in r["nota"] or "Não são fato" in r["nota"]


def test_sem_hora_erro_claro_nos_sistemas_que_precisam():
    r = calcular_tudo(_pessoa(hora=None))
    assert "erro" in r["sistemas"]["astrologia_ocidental"]
    assert "Hora exata" in r["sistemas"]["astrologia_ocidental"]["erro"]
    assert "erro" in r["sistemas"]["desenho_humano"]
    # Numerologia não precisa de hora.
    assert "erro" not in r["sistemas"]["numerologia_cabalistica"]


def test_pessoa_validacao():
    with pytest.raises(ValueError):
        Pessoa(nome="", nascimento=date(1994, 6, 25))
    with pytest.raises(ValueError):
        Pessoa(nome="Teste", nascimento=date(1994, 6, 25), latitude=100.0)


def test_pessoa_fuso_por_nome_iana():
    p = _pessoa()
    assert p.fuso_horario == -3.0


def test_interpretacao_nao_e_fato():
    from autoconhecimento_fde.interpretacao import texto_simbolico
    texto = texto_simbolico("desenho_humano", "Projector")
    assert "simbólica" in texto.lower() or "simbolicamente" in texto.lower()
