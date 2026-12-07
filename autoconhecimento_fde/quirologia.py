"""Quirologia (leitura da mão) — NÃO calculável a partir de nome/data/hora.

Este módulo existe para deixar isso explícito no motor: a quirologia
precisa da mão (foto ou observação direta das linhas). Em vez de
inventar um resultado, o motor devolve um estado claro de
"não calculável" e, se o usuário fornecer observações manuais
(comprimento relativo das linhas, em uma escala 0–2), devolve uma
leitura simbólica dessas observações — sempre marcada como
autorrelato/observação, não como cálculo.
"""
from __future__ import annotations


def calcular(observacoes: dict | None = None) -> dict:
    base = {
        "sistema": "Quirologia (leitura da mão)",
        "calculavel_por_data": False,
        "status": "nao_calculavel_por_data_de_nascimento",
        "motivo": "A quirologia precisa da mão (linhas, montes, formato). "
                  "Nome, data, hora e local não contêm essa informação.",
        "proximo_passo": "Forneça observações manuais (ex.: linha_da_vida='longa') "
                         "ou uma foto da palma — o que ainda exigiria leitura humana.",
    }
    if not observacoes:
        return base
    # Leitura simbólica apenas das observações fornecidas (0=curta/fraca, 1=média, 2=longa/forte).
    linhas = {k: v for k, v in observacoes.items() if k in
             ("linha_da_vida", "linha_da_cabeca", "linha_do_coracao", "linha_do_destino")}
    return {**base, "status": "leitura_de_observacoes_manuais",
            "observacoes": linhas,
            "nota": "Interpretação simbólica das observações informadas pelo usuário, não um cálculo."}


def calcular_todas(observacoes: dict | None = None) -> dict:
    return {"quirologia": calcular(observacoes)}
