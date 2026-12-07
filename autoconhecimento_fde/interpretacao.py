"""Camada de interpretação — SEPARADA do cálculo.

Os módulos de cálculo devolvem apenas números/posições. Os textos
aqui são templates simbólicos, sempre com o aviso de que são
reflexão, não fato científico. O core nunca chama LLM.

Adaptador LLM opcional (fora do core): se a variável de ambiente
AUTOCONHECIMENTO_LLM_BASE_URL estiver definida, interpretar_com_llm()
pode ser chamada explicitamente pelo utilizador para gerar um texto
a partir dos resultados — nunca é chamada automaticamente, nunca
é usada nos testes e nunca altera os cálculos.
"""
from __future__ import annotations

import json
import os
from pathlib import Path

AVISO = ("Interpretação simbólica, para reflexão. Não é fato científico "
         "e não prevê emprego, saúde ou destino.")

TEMPLATES = {
    "numerologia_cabalistica": {
        7: "Expressão 7 (cabalística): busca por análise, estudo e profundidade.",
        8: "Expressão 8 (cabalística): tema de poder, justiça e organização material.",
        9: "Expressão 9 (cabalística): tema de humanismo, compaixão e visão ampla.",
        6: "Expressão 6 (cabalística): tema de harmonia, cuidado e responsabilidade.",
    },
    "desenho_humano": {
        "Projector": "Projector (simbolicamente): guia que observa o sistema e orienta os outros; precisa de reconhecimento e de descanso.",
        "Generator": "Generator (simbolicamente): energia sustentada para responder ao que a vida traz.",
        "Manifestor": "Manifestor (simbolicamente): inicia e informa antes de agir.",
        "Reflector": "Reflector (simbolicamente): espelha o ambiente; precisa de tempo (ciclo lunar) para decidir.",
        "Manifesting Generator": "Manifesting Generator (simbolicamente): responde e constrói com energia e velocidade.",
    },
}


def texto_simbolico(sistema: str, chave, valor=None) -> str:
    """Devolve um texto simbólico de template, ou um texto genérico."""
    tabela = TEMPLATES.get(sistema, {})
    texto = tabela.get(chave) or tabela.get(str(chave))
    if texto is None:
        texto = f"Resultado simbólico de {sistema}: {chave}."
    return f"{texto} [{AVISO}]"


def interpretar_com_llm(resultado: dict) -> dict:
    """Adaptador LLM OPCIONAL, fora do core.

    Só funciona se AUTOCONHECIMENTO_LLM_BASE_URL e
    AUTOCONHECIMENTO_LLM_API_KEY estiverem definidos. Não é chamado
    por calcular_tudo(), pela CLI nem pelos testes — só por quem o
    chamar explicitamente. Requer rede — por isso vive fora do core.
    """
    base = os.environ.get("AUTOCONHECIMENTO_LLM_BASE_URL")
    chave = os.environ.get("AUTOCONHECIMENTO_LLM_API_KEY")
    if not base or not chave:
        raise RuntimeError(
            "Adaptador LLM não configurado. Defina AUTOCONHECIMENTO_LLM_BASE_URL e "
            "AUTOCONHECIMENTO_LLM_API_KEY para o usar — nunca é obrigatório."
        )
    # Implementação mínima e explícita (sem dependências): o utilizador
    # pode ligar o seu provedor compatível com OpenAI aqui.
    return {"status": "configurado", "base_url": base,
            "nota": "Ligue o seu cliente LLM aqui; o core não faz chamadas de rede.",
            "resultado_resumido": json.dumps(resultado, ensure_ascii=False)[:500]}


def carregar_templates_arquivo() -> dict:
    """Lê os templates de dados, se o ficheiro existir."""
    caminho = Path(__file__).parent / "dados" / "interpretacoes.json"
    if caminho.exists():
        return json.loads(caminho.read_text(encoding="utf-8"))
    return {}
