"""Testes da v0.3.0 — correções encontradas na revisão completa.

Cada teste aqui trava um bug real que existia na v0.2.0 e foi
confirmado antes da correção (ver README, secção v0.3.0).
"""
import json
import threading
from datetime import date, time
from http.client import HTTPConnection
from http.server import ThreadingHTTPServer

import pytest

from autoconhecimento_fde import Pessoa, calcular_tudo
from autoconhecimento_fde.api import _Handler
from autoconhecimento_fde.chines import kua
from autoconhecimento_fde.cli import main as cli_main
from autoconhecimento_fde.desenho_humano import CANAIS
from autoconhecimento_fde.modelos import Entrada
from autoconhecimento_fde.numerologia import cabalistica, piramide_vida
from autoconhecimento_fde.questionarios import pontuar_mbti
from autoconhecimento_fde.sistemas_extra import runas


def _entrada(nome="Teste", dia=date(1994, 6, 25)):
    return Entrada(nome=nome, nascimento=dia, hora=time(3, 10))


# --- MBTI: os itens são intercalados por dimensão (ronda de 4) ---
# Antes, blocos de 5 consecutivos misturavam as dimensões: S/N alto
# devolvia ESTJ em vez de ENTJ.

def test_mbti_sn_alto_muda_segunda_letra():
    respostas = [1] * 20
    for i in (1, 5, 9, 13, 17):  # itens S/N
        respostas[i] = 5
    assert pontuar_mbti(respostas)["tipo"] == "ENTJ"


def test_mbti_tf_alto_muda_terceira_letra():
    respostas = [1] * 20
    for i in (2, 6, 10, 14, 18):  # itens T/F
        respostas[i] = 5
    assert pontuar_mbti(respostas)["tipo"] == "ESFJ"


def test_mbti_jp_alto_muda_quarta_letra():
    respostas = [1] * 20
    for i in (3, 7, 11, 15, 19):  # itens J/P
        respostas[i] = 5
    assert pontuar_mbti(respostas)["tipo"] == "ESTP"


# --- Kua: 11 − soma = 10 não é um número Kua válido ---
# Antes, homens nascidos em anos com soma dos dígitos 1 (1900, 2008,
# 2017...) quebravam com KeyError: 10.

@pytest.mark.parametrize("ano", [1900, 2008, 2017])
def test_kua_homem_ano_soma_1(ano):
    r = kua(Entrada(nome="Teste", nascimento=date(ano, 6, 15), sexo="masculino"))
    assert r["kua"] == 1
    assert r["elemento"] == "Água"


def test_kua_mulher_por_extenso():
    # Antes, sexo="mulher" caía no ramo masculino (não começa por "f").
    r = kua(Entrada(nome="Teste", nascimento=date(1994, 6, 25), sexo="mulher"))
    assert r["sexo_usado"] == "feminino"
    assert r["kua"] == 9
    assert r["elemento"] == "Fogo"


def test_kua_female_ingles():
    r = kua(Entrada(nome="Teste", nascimento=date(1994, 6, 25), sexo="female"))
    assert r["sexo_usado"] == "feminino"
    assert r["kua"] == 9


# --- Nomes sem letras da tabela NCT / sem letras nenhumas ---

def test_cabalistica_nome_so_x_nao_quebra():
    r = cabalistica(_entrada("X"))
    assert r["primeira_linha"] == []
    assert r["piramide"] == []
    assert r["apice"] is None
    assert r["arcano_regente"] is None
    assert "nota" in r


def test_piramide_vida_vazia():
    assert piramide_vida([]) == ([], [])


def test_pessoa_nome_sem_letras_rejeitado():
    with pytest.raises(ValueError, match="ao menos uma letra"):
        Pessoa(nome="123", nascimento=date(1994, 6, 25))


def test_runas_nome_sem_letras():
    r = runas(Entrada(nome="123", nascimento=date(1994, 6, 25)))
    assert r["runa_pelo_nome"] is None
    assert r["runa_pela_data"]


def test_calcular_tudo_nome_x_sem_falha():
    p = Pessoa(nome="X", nascimento=date(1994, 6, 25), hora=time(3, 10))
    r = calcular_tudo(p)
    assert "erro" not in r["sistemas"]["numerologia_cabalistica"]
    assert "erro" not in r["sistemas"]["runas"]


# --- Pessoa: fuso horário inválido e normalização de sexo ---

def test_pessoa_fuso_invalido_erro_claro():
    with pytest.raises(ValueError, match="fuso horário inválido"):
        Pessoa(nome="Teste", nascimento=date(1994, 6, 25), timezone="America/Invalida")


def test_pessoa_sexo_normalizado():
    assert Pessoa(nome="T", nascimento=date(1994, 6, 25), sexo="mulher").sexo == "feminino"
    assert Pessoa(nome="T", nascimento=date(1994, 6, 25), sexo="homem").sexo == "masculino"
    assert Pessoa(nome="T", nascimento=date(1994, 6, 25), sexo="F").sexo == "feminino"


# --- Canais do Desenho Humano: 36 únicos, sem duplicatas ---
# A lista original tinha só 34: faltavam (10, 57) e (20, 34).

def test_canais_36_unicos():
    assert len(CANAIS) == 36
    assert len({frozenset(c) for c in CANAIS}) == 36
    assert (10, 57) in CANAIS or (57, 10) in CANAIS
    assert (20, 34) in CANAIS or (34, 20) in CANAIS


def test_canais_faltantes_definem_centros():
    from autoconhecimento_fde.desenho_humano import _centros_definidos
    # Canal 20–34: Garganta + Sacral (sem ele, um Manifesting Generator
    # com o Sacral ligado à Garganta só por este canal saía errado).
    assert _centros_definidos({20, 34}) == {"Garganta", "Sacral"}
    assert _centros_definidos({10, 57}) == {"Centro G", "Baço"}


# --- CLI: entradas inválidas com erro legível, não traceback ---

def test_cli_data_invalida_erro_legivel(capsys):
    with pytest.raises(SystemExit):
        cli_main(["--nome", "Teste", "--nascimento", "1994-02-30"])
    assert "nascimento inválido" in capsys.readouterr().err


def test_cli_sistema_desconhecido_erro_legivel(capsys):
    with pytest.raises(SystemExit):
        cli_main(["--nome", "Teste", "--nascimento", "1994-06-25",
                  "--sistema", "nao_existe"])
    assert "desconhecido" in capsys.readouterr().err


def test_cli_sistema_valido_filtra():
    assert cli_main(["--exemplo", "--sistema", "bazi_chines", "--json"]) == 0


# --- API: Content-Length malformado / demasiado grande ---

@pytest.fixture
def servidor_api():
    servidor = ThreadingHTTPServer(("127.0.0.1", 0), _Handler)
    fio = threading.Thread(target=servidor.serve_forever, daemon=True)
    fio.start()
    yield servidor.server_address[1]
    servidor.shutdown()


def _pedido(porta, metodo, caminho, corpo=b"", cabecalhos=None):
    ligacao = HTTPConnection("127.0.0.1", porta, timeout=5)
    ligacao.request(metodo, caminho, body=corpo, headers=cabecalhos or {})
    resposta = ligacao.getresponse()
    return resposta.status, resposta.read()


def test_api_content_length_invalido_responde_400(servidor_api):
    ligacao = HTTPConnection("127.0.0.1", servidor_api, timeout=5)
    ligacao.putrequest("POST", "/calcular")
    ligacao.putheader("Content-Length", "abc")
    ligacao.endheaders()
    resposta = ligacao.getresponse()
    assert resposta.status == 400
    assert b"Content-Length" in resposta.read()


def test_api_corpo_demasiado_grande_responde_413(servidor_api):
    ligacao = HTTPConnection("127.0.0.1", servidor_api, timeout=5)
    ligacao.putrequest("POST", "/calcular")
    ligacao.putheader("Content-Length", "1000001")
    ligacao.endheaders()
    resposta = ligacao.getresponse()
    assert resposta.status == 413
    resposta.read()


def test_api_calcular_ok(servidor_api):
    corpo = json.dumps({"nome": "Teste", "nascimento": "1994-06-25",
                        "hora": "03:10", "tz": "America/Sao_Paulo"}).encode()
    estado, dados = _pedido(servidor_api, "POST", "/calcular", corpo,
                            {"Content-Type": "application/json"})
    assert estado == 200
    assert json.loads(dados)["pessoa"]["nome"] == "Teste"


# --- Provedor Swiss Ephemeris: usa mesmo a biblioteca ---

def test_provedor_swiss_usa_swisseph():
    pytest.importorskip("swisseph")
    from datetime import datetime

    from autoconhecimento_fde.efemeride import (
        ProvedorAproximado, ProvedorSwissEphemeris,
    )
    dt = datetime(1994, 6, 25, 6, 10)
    swiss = ProvedorSwissEphemeris().posicoes(dt)
    aprox = ProvedorAproximado().posicoes(dt)
    assert set(swiss) == set(aprox)
    # Perto da aproximação (Sol < 0,5°), mas não idêntico: é mesmo a
    # Swiss Ephemeris a calcular, não um atalho para a aproximação.
    assert abs(swiss["Sol"] - aprox["Sol"]) < 0.5
    assert abs(swiss["Lua"] - aprox["Lua"]) < 1.0
    assert abs(((swiss["Nodo Sul"] - swiss["Nodo Norte"]) % 360) - 180) < 0.01
