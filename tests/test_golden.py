"""Golden file: exemplo Sérgio Henrique da Silva, 25/06/1994 03:10, São Paulo.

O ficheiro exemplos/golden_sergio.json é gerado a partir de uma
execução verificada. Este teste compara os valores-chave calculados
agora com os valores gravados — qualquer mudança de algoritmo que
altere um resultado deve ser intencional e atualizar o golden file.
"""
import json
from datetime import date, time
from pathlib import Path

from autoconhecimento_fde import Pessoa, calcular_tudo

GOLDEN = Path(__file__).parent.parent / "exemplos" / "golden_sergio.json"


def _pessoa():
    return Pessoa(nome="Sérgio Henrique da Silva", nascimento=date(1994, 6, 25),
                  hora=time(3, 10), timezone="America/Sao_Paulo",
                  latitude=-23.5505, longitude=-46.6333,
                  cidade="São Paulo", pais="Brasil")


def test_golden_file_existe_e_bate():
    assert GOLDEN.exists(), "gere o golden com: python scripts/gerar_golden.py"
    golden = json.loads(GOLDEN.read_text(encoding="utf-8"))
    resultado = calcular_tudo(_pessoa())
    # Compara os valores-chave, não o JSON inteiro (ordem/formatação pode variar).
    for chave, esperado in golden["valores_chave"].items():
        sistema, campo = chave.split(".", 1)
        obtido = resultado["sistemas"][sistema]["dados"]
        for parte in campo.split("."):
            obtido = obtido[parte]
        assert obtido == esperado, f"{chave}: esperado {esperado}, obtido {obtido}"
