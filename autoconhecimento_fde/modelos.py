"""Modelos de entrada/saída do motor.

Comentários em pt-BR. Tudo aqui é dado de entrada fornecido pelo usuário;
nada é inferido de outra fonte.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, time


def normalizar_sexo(sexo: str | None) -> str:
    """Normaliza as variantes de sexo usadas pelo número Kua.

    "mulher"/"female"/"f" -> "feminino"; "homem"/"male"/"m" -> "masculino".
    Qualquer outro valor é devolvido como está (o Kua trata tudo o que
    não começa por "f" como masculino, como antes).
    """
    s = (sexo or "masculino").strip().lower()
    if s in ("f", "feminino", "mulher", "female", "woman"):
        return "feminino"
    if s in ("m", "masculino", "homem", "male", "man"):
        return "masculino"
    return s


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
        self.sexo = normalizar_sexo(self.sexo)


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
