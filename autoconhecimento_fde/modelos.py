"""Modelos de entrada/saída do motor.

Comentários em pt-BR. Tudo aqui é dado de entrada fornecido pelo usuário;
nada é inferido de outra fonte.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, time


@dataclass
class Entrada:
    """Dados de nascimento usados por todos os sistemas."""

    nome: str
    nascimento: date
    hora: time | None = None  # None = hora desconhecida; sistemas que exigem hora ficam aproximados
    cidade: str = ""
    latitude: float = -23.5505  # São Paulo, padrão do exemplo
    longitude: float = -46.6333
    fuso_horario: float = -3.0  # horas em relação a UTC (ex.: -3 = America/Sao_Paulo)
    sexo: str = "masculino"  # usado só onde a fórmula tradicional difere por sexo (ex.: Kua)

    def __post_init__(self) -> None:
        self.nome = self.nome.strip()
        if not self.nome:
            raise ValueError("nome não pode ser vazio")
        self.sexo = self.sexo.strip().lower() or "masculino"


@dataclass
class Aviso:
    """Limitação / aproximação de um cálculo."""

    sistema: str
    mensagem: str


@dataclass
class Resultado:
    """Resultado completo de todos os sistemas."""

    entrada: Entrada
    sistemas: dict = field(default_factory=dict)
    avisos: list[Aviso] = field(default_factory=list)

    def aviso(self, sistema: str, mensagem: str) -> None:
        self.avisos.append(Aviso(sistema=sistema, mensagem=mensagem))
