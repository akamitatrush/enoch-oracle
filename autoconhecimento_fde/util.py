"""Utilidades matemáticas: ângulos, datas julianas, signos."""
from __future__ import annotations

import math
from datetime import date, datetime, time, timedelta, timezone

SIGNOS = [
    "Áries", "Touro", "Gêmeos", "Câncer", "Leão", "Virgem",
    "Libra", "Escorpião", "Sagitário", "Capricórnio", "Aquário", "Peixes",
]
SIGNOS_EN = [
    "Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo",
    "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces",
]


def norm360(x: float) -> float:
    """Normaliza um ângulo para [0, 360)."""
    return x % 360.0


def norm180(x: float) -> float:
    """Normaliza um ângulo para (-180, 180]."""
    return (x + 180.0) % 360.0 - 180.0


def signo_de(longitude: float) -> tuple[str, float]:
    """Retorna (signo, grau dentro do signo) para uma longitude eclíptica."""
    lon = norm360(longitude)
    idx = int(lon // 30)
    return SIGNOS[idx], lon - idx * 30.0


def signo_en(longitude: float) -> str:
    return SIGNOS_EN[int(norm360(longitude) // 30)]


def dia_juliano(dt: datetime) -> float:
    """Dia Juliano (algoritmo padrão, válido para datas gregorianas)."""
    # Converte para UTC antes de calcular.
    y, m = dt.year, dt.month
    d = dt.day + (dt.hour + dt.minute / 60.0 + dt.second / 3600.0) / 24.0
    if m <= 2:
        y -= 1
        m += 12
    a = math.floor(y / 100)
    b = 2 - a + math.floor(a / 4)
    return math.floor(365.25 * (y + 4716)) + math.floor(30.6001 * (m + 1)) + d + b - 1524.5


def data_hora_utc(nasc: date, hora: time | None, fuso: float) -> datetime:
    """Data/hora de nascimento em UTC, a partir do fuso informado."""
    h = hora or time(12, 0)
    local = datetime(nasc.year, nasc.month, nasc.day, h.hour, h.minute, h.second,
                     tzinfo=timezone(timedelta(hours=fuso)))
    return local.astimezone(timezone.utc).replace(tzinfo=None)


def tempo_sideral_gm(dt_utc: datetime) -> float:
    """Tempo sideral médio de Greenwich, em graus (fórmula IAU simplificada)."""
    jd = dia_juliano(dt_utc)
    t = (jd - 2451545.0) / 36525.0
    gmst = 280.46061837 + 360.98564736629 * (jd - 2451545.0) \
        + 0.000387933 * t * t - t * t * t / 38710000.0
    return norm360(gmst)


def reduzir(n: int, preservar_mestres: bool = False) -> int:
    """Reduz um número somando os dígitos até 1 dígito (ou 11/22 se preservar_mestres)."""
    while n > 9:
        if preservar_mestres and n in (11, 22):
            return n
        n = sum(int(d) for d in str(n))
    return n


def soma_digitos(n: int) -> int:
    return sum(int(d) for d in str(abs(n)))


def remover_acentos(texto: str) -> str:
    """Remove acentos, mantendo só A-Z (base para as numerologias)."""
    import unicodedata
    norm = unicodedata.normalize("NFD", texto.upper())
    return "".join(c for c in norm if unicodedata.category(c) != "Mn")
