"""Gera exemplos/golden_sergio.json a partir de uma execução verificada.

Uso: python scripts/gerar_golden.py
Só deve ser corrido depois de verificar manualmente os valores.
"""
import json
import sys
from datetime import date, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from autoconhecimento_fde import Pessoa, calcular_tudo  # noqa: E402

PESSOA = Pessoa(nome="Sérgio Henrique da Silva", nascimento=date(1994, 6, 25),
                hora=time(3, 10), timezone="America/Sao_Paulo",
                latitude=-23.5505, longitude=-46.6333,
                cidade="São Paulo", pais="Brasil")


def _extrair(resultado: dict) -> dict:
    s = resultado["sistemas"]
    return {
        "numerologia_cabalistica.cabalistica.expressao": s["numerologia_cabalistica"]["dados"]["cabalistica"]["expressao"],
        "numerologia_cabalistica.cabalistica.motivacao": s["numerologia_cabalistica"]["dados"]["cabalistica"]["motivacao"],
        "numerologia_cabalistica.cabalistica.impressao": s["numerologia_cabalistica"]["dados"]["cabalistica"]["impressao"],
        "numerologia_cabalistica.cabalistica.destino": s["numerologia_cabalistica"]["dados"]["cabalistica"]["destino"],
        "numerologia_cabalistica.cabalistica.apice": s["numerologia_cabalistica"]["dados"]["cabalistica"]["apice"],
        "astrologia_ocidental.ocidental.planetas.Sol.signo": s["astrologia_ocidental"]["dados"]["ocidental"]["planetas"]["Sol"]["signo"],
        "astrologia_ocidental.ocidental.ascendente.signo": s["astrologia_ocidental"]["dados"]["ocidental"]["ascendente"]["signo"],
        "desenho_humano.desenho_humano.tipo": s["desenho_humano"]["dados"]["desenho_humano"]["tipo"],
        "desenho_humano.desenho_humano.perfil": s["desenho_humano"]["dados"]["desenho_humano"]["perfil"],
        "bazi_chines.bazi.dia.tronco": s["bazi_chines"]["dados"]["bazi"]["dia"]["tronco"],
        "bazi_chines.bazi.dia.ramo": s["bazi_chines"]["dados"]["bazi"]["dia"]["ramo"],
        "bazi_chines.bazi.ano.tronco": s["bazi_chines"]["dados"]["bazi"]["ano"]["tronco"],
        "nine_star_ki.nine_star_ki.estrela_do_ano_honmei.numero": s["nine_star_ki"]["dados"]["nine_star_ki"]["estrela_do_ano_honmei"]["numero"],
        "maia.maia.kin": s["maia"]["dados"]["maia"]["kin"],
        "celta.celta.arvore": s["celta"]["dados"]["celta"]["arvore"],
        "tarot.tarot.carta_nascimento": s["tarot"]["dados"]["tarot"]["carta_nascimento"],
        "kua_feng_shui.kua.kua": s["kua_feng_shui"]["dados"]["kua"]["kua"],
    }


if __name__ == "__main__":
    resultado = calcular_tudo(PESSOA)
    saida = {
        "pessoa": resultado["pessoa"],
        "nota": "Valores-chave verificados manualmente em 2026-12-06. "
                "Se um algoritmo mudar, atualize este ficheiro intencionalmente.",
        "valores_chave": _extrair(resultado),
    }
    caminho = Path(__file__).parent.parent / "exemplos" / "golden_sergio.json"
    caminho.write_text(json.dumps(saida, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Golden gravado em {caminho}")
    print(json.dumps(saida["valores_chave"], ensure_ascii=False, indent=2))
