"""Testes de Desenho Humano, Gene Keys e I Ching."""
from datetime import date, time

from autoconhecimento_fde.desenho_humano import desenho_humano, gene_keys, portao_linha
from autoconhecimento_fde.modelos import Entrada
from autoconhecimento_fde.sistemas_extra import i_ching


def _entrada():
    return Entrada(nome="Sérgio Henrique da Silva", nascimento=date(1994, 6, 25),
                   hora=time(3, 10), latitude=-23.5505, longitude=-46.6333)


def test_portao_41_ancora():
    # Portão 41 começa a 2° de Aquário (302°).
    assert portao_linha(302.0) == (41, 1)
    assert portao_linha(307.625) == (19, 1)


def test_desenho_humano_sergio():
    r = desenho_humano(_entrada())
    # Tipo calculado pelo motor (aproximado): Projector — coincide com o
    # tipo que o Sérgio diz ser. O perfil calculado é 6/5; o Sérgio
    # diz ser 6/2 — a diferença está documentada no README (efeméride
    # aproximada + data do Design). O teste trava o valor calculado,
    # não o valor afirmado pelo usuário.
    assert r["tipo"] == "Projector"
    assert r["perfil"] == "6/5"
    assert r["sol_personalidade"] == {"portao": 15, "linha": 6}
    assert r["estrategia"] == "Esperar o convite / reconhecimento"
    assert r["centros_definidos"]


def test_gene_keys_esferas():
    r = gene_keys(_entrada())
    assert r["obra_da_vida_gene_key"] == 15
    assert r["evolucao_gene_key"] == 10
    assert r["radiancia_gene_key"] == 17


def test_i_ching_portao_15():
    r = i_ching(_entrada())
    assert r["hexagrama_do_sol_portao"]["numero"] == 15
    assert 1 <= r["hexagrama_pela_data"]["numero"] <= 64
