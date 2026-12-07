"""Testes dos questionários de autorrelato (não são cálculo por data)."""
import pytest

from autoconhecimento_fde.questionarios import (
    pontuar_big_five, pontuar_eneagrama, pontuar_mbti,
)


def test_eneagrama_tipo_1():
    # Respostas altas só nas posições do tipo 1 (índices 0 e 9).
    respostas = [5 if i in (0, 9) else 1 for i in range(18)]
    r = pontuar_eneagrama(respostas)
    assert r["tipo_provavel"].startswith("1 —")


def test_eneagrama_validacao():
    with pytest.raises(ValueError):
        pontuar_eneagrama([3] * 10)


def test_mbti_todas_primeiro_polo():
    r = pontuar_mbti([1] * 20)
    assert r["tipo"] == "ESTJ"


def test_mbti_todas_segundo_polo():
    r = pontuar_mbti([5] * 20)
    assert r["tipo"] == "INFP"


def test_big_five_medias():
    r = pontuar_big_five([3] * 20)
    assert all(v == 3.0 for v in r["pontos_medios_1_a_5"].values())
    assert len(r["pontos_medios_1_a_5"]) == 5
