"""Core puro e determinístico do motor do Oráculo.

Arquitetura:
    Pessoa (entrada normalizada)
        -> Registry de plugins (cada sistema implementa calcular(pessoa))
        -> calcular_tudo(pessoa) -> dict JSON com todos os sistemas
        -> interpretação separada (interpretacao.py), fora do core

Regras do core:
- Nenhum plugin pode chamar API paga, rede ou LLM.
- Cada plugin declara metadados: nome, versão, precisão (exato/aproximado),
  fontes e requisitos de entrada (ex.: precisa de hora exata).
- Se faltar a hora exata, os plugins que precisam dela devolvem um erro
  claro em vez de inventar um resultado.
- Adicionar um sistema novo = criar um módulo com calcular() e registrá-lo
  (ver README, "Adicionar um novo sistema em 5 passos").
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date, time
from typing import Callable

from .modelos import Entrada, normalizar_sexo
from .util import remover_acentos


@dataclass
class Pessoa:
    """Entrada normalizada. É a única forma de entrada do core.

    timezone pode ser um nome IANA ("America/Sao_Paulo") ou um desvio
    em horas (ex.: -3.0). latitude/longitude em graus decimais.
    hora=None significa "hora desconhecida" — sistemas que precisam
    dela devolvem erro claro (ver calcular_tudo).
    """

    nome: str
    nascimento: date
    hora: time | None = None
    timezone: str | float = -3.0
    latitude: float = -23.5505
    longitude: float = -46.6333
    cidade: str = ""
    pais: str = ""
    sexo: str = "masculino"

    def __post_init__(self) -> None:
        self.nome = self.nome.strip()
        if not self.nome:
            raise ValueError("nome não pode ser vazio")
        if not any("A" <= c <= "Z" for c in remover_acentos(self.nome)):
            # Sem letras, as numerologias devolviam 0 (fora da escala 1–9)
            # e a cabalística quebrava no Triângulo da Vida.
            raise ValueError("nome precisa conter ao menos uma letra")
        if not -90.0 <= self.latitude <= 90.0:
            raise ValueError("latitude deve estar entre -90 e 90")
        if not -180.0 <= self.longitude <= 180.0:
            raise ValueError("longitude deve estar entre -180 e 180")
        self.sexo = normalizar_sexo(self.sexo)
        if isinstance(self.timezone, str):
            # Falhar já aqui, com mensagem clara, em vez de um
            # ZoneInfoNotFoundError lá dentro do cálculo.
            from zoneinfo import ZoneInfo
            try:
                ZoneInfo(self.timezone)
            except Exception as exc:
                raise ValueError(
                    f"fuso horário inválido: {self.timezone!r} "
                    "(use um nome IANA, ex.: America/Sao_Paulo, ou um desvio em horas, ex.: -3)"
                ) from exc

    @property
    def fuso_horario(self) -> float:
        """Desvio em horas em relação a UTC."""
        if isinstance(self.timezone, (int, float)):
            return float(self.timezone)
        # Nome IANA: resolve sem rede, via zoneinfo (stdlib).
        from datetime import datetime
        from zoneinfo import ZoneInfo
        dt = datetime(self.nascimento.year, self.nascimento.month, self.nascimento.day, 12, 0,
                      tzinfo=ZoneInfo(str(self.timezone)))
        return dt.utcoffset().total_seconds() / 3600.0

    def como_entrada(self) -> Entrada:
        """Converte para o modelo interno usado pelos módulos de cálculo."""
        return Entrada(nome=self.nome, nascimento=self.nascimento, hora=self.hora,
                       cidade=self.cidade, latitude=self.latitude, longitude=self.longitude,
                       fuso_horario=self.fuso_horario, sexo=self.sexo)


@dataclass
class Plugin:
    """Metadados + função de cálculo de um sistema."""

    chave: str
    nome: str
    versao: str
    precisao: str  # "exato" ou "aproximado"
    fontes: str
    requer_hora_exata: bool
    calcular: Callable[[Entrada], dict]


@dataclass
class ResultadoSistema:
    chave: str
    nome: str
    precisao: str
    dados: dict | None = None
    erro: str | None = None


# Registry: chave -> Plugin. Descoberto em motor.py (que importa os plugins).
REGISTRO: dict[str, Plugin] = {}


def registrar(plugin: Plugin) -> Plugin:
    """Regista um plugin. Chamar isto no fim do módulo do sistema."""
    REGISTRO[plugin.chave] = plugin
    return plugin


def listar_sistemas() -> list[dict]:
    return [{"chave": p.chave, "nome": p.nome, "versao": p.versao,
             "precisao": p.precisao, "fontes": p.fontes,
             "requer_hora_exata": p.requer_hora_exata}
            for p in REGISTRO.values()]


def calcular_tudo(pessoa: Pessoa, apenas: list[str] | None = None) -> dict:
    """Calcula todos os sistemas registados e devolve um só JSON.

    Sistemas que requerem hora exata e não a têm devolvem erro claro
    em "erro" — nunca um resultado inventado.
    Questionários (Eneagrama/MBTI/Big Five) e Quirologia não são
    calculados por data: aparecem com o seu estado próprio.
    """
    entrada = pessoa.como_entrada()
    sistemas: dict[str, dict] = {}
    avisos: list[dict] = []
    for chave, plugin in REGISTRO.items():
        if apenas is not None and chave not in apenas:
            continue
        if plugin.requer_hora_exata and pessoa.hora is None:
            sistemas[chave] = {
                "nome": plugin.nome, "precisao": plugin.precisao,
                "erro": ("Hora exata de nascimento não informada. Este sistema "
                         "precisa da hora exata (casas, Ascendente, Desenho Humano). "
                         "Informe a hora para calculá-lo."),
            }
            avisos.append({"sistema": chave, "mensagem": "hora exata ausente"})
            continue
        try:
            dados = plugin.calcular(entrada)
            sistemas[chave] = {"nome": plugin.nome, "precisao": plugin.precisao, "dados": dados}
        except Exception as exc:  # noqa: BLE001 — o core nunca deve quebrar por um plugin
            sistemas[chave] = {"nome": plugin.nome, "precisao": plugin.precisao,
                               "erro": f"Falha no cálculo: {exc}"}
    return {
        "pessoa": {"nome": pessoa.nome, "nascimento": pessoa.nascimento.isoformat(),
                   "hora": pessoa.hora.isoformat() if pessoa.hora else None,
                   "cidade": pessoa.cidade, "pais": pessoa.pais,
                   "latitude": pessoa.latitude, "longitude": pessoa.longitude},
        "sistemas": sistemas,
        "avisos": avisos,
        "nota": ("Resultados simbólicos, para reflexão. Não são fato científico "
                 "e não preveem emprego, saúde ou destino."),
    }
