"""Efeméride aproximada, gratuita e sem dependências.

Método: elementos orbitais médios JPL (tabela de baixa precisão,
válida aprox. 1800–2050) + solução de Kepler para os planetas,
Sol a partir da Terra heliocêntrica e Lua por teoria simplificada
(com as principais perturbações). Precisão típica: Sol ~0,01°,
Lua ~0,3°, planetas ~0,1–1°. Suficiente para signos, casas e
gates (cada gate tem 5,625°), mas NÃO é efeméride profissional
(Swiss Ephemeris / JPL). Todo resultado astrológico deste projeto
deve ser apresentado como aproximado.

Referência dos elementos: JPL, "Keplerian Elements for Approximate
Positions of the Major Planets" (Standish).
"""
from __future__ import annotations

import math
from datetime import datetime

from .util import dia_juliano, norm360

OBLIQUIDADE = 23.4392811  # graus, J2000 (aproximação suficiente aqui)

# a (UA), e, I (graus), L (graus), longitude do periélio (graus), nó ascendente (graus)
# e as taxas por século juliano.
_ELEMENTOS = {
    "Mercúrio": (0.38709927, 0.20563593, -7.00497902, 252.25032350, 77.45779628, 48.33076593,
                 0.00000037, 0.00001906, -0.00594749, 149472.67411175, 0.16047689, -0.12534081),
    "Vênus": (0.72333566, 0.00677672, 3.39467605, 181.97909950, 131.60246718, 76.67984255,
              0.00000390, -0.00004107, -0.00078890, 58517.81538729, 0.00268329, -0.27769418),
    "Terra": (1.00000261, 0.01671123, -0.00001531, 100.46457166, 102.93768193, 0.0,
              0.00000562, -0.00004392, -0.01294668, 35999.37244981, 0.32327364, 0.0),
    "Marte": (1.52371034, 0.09339410, 1.84969142, -4.55343205, -23.94362959, 49.55953891,
              0.00001847, 0.00007882, -0.00813131, 19140.30268499, 0.44441088, -0.29257343),
    "Júpiter": (5.20288700, 0.04838624, 1.30439695, 34.39644051, 14.72847983, 100.47390909,
                -0.00011607, -0.00013253, -0.00183714, 3034.74612775, 0.21252668, 0.20469106),
    "Saturno": (9.53667594, 0.05386179, 2.48599187, 49.95424423, 92.59887831, 113.66242448,
                -0.00125060, -0.00050991, 0.00193609, 1222.49362201, -0.41897216, -0.28867794),
    "Urano": (19.18916464, 0.04725744, 0.77263783, 313.23810451, 170.95427630, 74.01692503,
              -0.00196176, -0.00004397, -0.00242939, 428.48202785, 0.40805281, 0.04240589),
    "Netuno": (30.06992276, 0.00859048, 1.77004347, -55.12002969, 44.96476227, 131.78422574,
               0.00026291, 0.00005105, 0.00035372, 218.45945325, -0.32241464, -0.00508664),
    "Plutão": (39.48211675, 0.24882730, 17.14001206, 238.92903833, 224.06891629, 110.30393684,
               -0.00031596, 0.00005170, 0.00004818, 145.20780515, -0.04062942, -0.18856020),
}
PLANETAS = ["Mercúrio", "Vênus", "Marte", "Júpiter", "Saturno", "Urano", "Netuno", "Plutão"]


def _kepler(m_graus: float, e: float) -> float:
    """Resolve a equação de Kepler (anomalia excêntrica, em radianos)."""
    m = math.radians(norm360(m_graus))
    ecc = m
    for _ in range(12):
        ecc = ecc - (ecc - e * math.sin(ecc) - m) / (1 - e * math.cos(ecc))
    return ecc


def _heliocentrica(nome: str, t_seculos: float) -> tuple[float, float, float]:
    """Posição heliocêntrica (x, y, z) em UA, no plano da eclíptica J2000."""
    a, e, inc, lon_m, peri, nodo, da, de, di, dl, dp, dn = _ELEMENTOS[nome]
    a += da * t_seculos
    e += de * t_seculos
    inc += di * t_seculos
    lon_m = norm360(lon_m + dl * t_seculos)
    peri = norm360(peri + dp * t_seculos)
    nodo = norm360(nodo + dn * t_seculos)
    arg_peri = peri - nodo
    m_anom = norm360(lon_m - peri)
    ecc = _kepler(m_anom, e)
    xv = a * (math.cos(ecc) - e)
    yv = a * math.sqrt(1 - e * e) * math.sin(ecc)
    v = math.atan2(yv, xv)  # anomalia verdadeira
    r = math.sqrt(xv * xv + yv * yv)
    inc_r, nodo_r, ap_r = map(math.radians, (inc, nodo, arg_peri))
    xh = r * (math.cos(nodo_r) * math.cos(v + ap_r) - math.sin(nodo_r) * math.sin(v + ap_r) * math.cos(inc_r))
    yh = r * (math.sin(nodo_r) * math.cos(v + ap_r) + math.cos(nodo_r) * math.sin(v + ap_r) * math.cos(inc_r))
    zh = r * (math.sin(v + ap_r) * math.sin(inc_r))
    return xh, yh, zh


def _lon_lat(x: float, y: float, z: float) -> tuple[float, float]:
    return norm360(math.degrees(math.atan2(y, x))), math.degrees(math.atan2(z, math.hypot(x, y)))


def posicoes_planetas(dt_utc: datetime) -> dict[str, float]:
    """Longitudes eclípticas geocêntricas (graus) de Sol, Lua e planetas.

    Retorna também "Nodo Norte" (médio) e "Nodo Sul".
    """
    jd = dia_juliano(dt_utc)
    t = (jd - 2451545.0) / 36525.0
    terra = _heliocentrica("Terra", t)
    sol_lon, _ = _lon_lat(-terra[0], -terra[1], -terra[2])  # Sol geocêntrico
    resultado: dict[str, float] = {"Sol": sol_lon}
    for nome in PLANETAS:
        xh, yh, zh = _heliocentrica(nome, t)
        gx, gy, gz = xh - terra[0], yh - terra[1], zh - terra[2]
        lon, _ = _lon_lat(gx, gy, gz)
        resultado[nome] = lon
    resultado["Lua"] = _lua(dt_utc, jd, sol_lon)
    # Nodo lunar médio: regressa ~19,34°/ano.
    nodo = norm360(125.04452 - 1934.136261 * t - 0.0020708 * t * t + t ** 3 / 450000.0)
    resultado["Nodo Norte"] = nodo
    resultado["Nodo Sul"] = norm360(nodo + 180.0)
    return resultado


def _lua(dt_utc: datetime, jd: float, sol_lon: float) -> float:
    """Longitude da Lua — teoria simplificada com as principais perturbações."""
    t = (jd - 2451545.0) / 36525.0
    l0 = norm360(218.3164477 + 481267.88123421 * t - 0.0015786 * t * t)
    d = norm360(297.8501921 + 445267.1114034 * t)  # elongação média Sol-Lua
    m_sol = norm360(357.5291092 + 35999.0502909 * t)
    m_lua = norm360(134.9633964 + 477198.8675055 * t)
    f = norm360(93.2720950 + 483202.0175233 * t)
    lon = l0 \
        + 6.289 * math.sin(math.radians(m_lua)) \
        + 1.274 * math.sin(math.radians(2 * d - m_lua)) \
        + 0.658 * math.sin(math.radians(2 * d)) \
        + 0.214 * math.sin(math.radians(2 * m_lua)) \
        - 0.186 * math.sin(math.radians(m_sol)) \
        - 0.114 * math.sin(math.radians(2 * f))
    return norm360(lon)


def ascendente_meio_ceu(dt_utc: datetime, latitude: float, longitude: float) -> tuple[float, float]:
    """Ascendente e Meio-do-Céu (graus), a partir do tempo sideral local."""
    from .util import tempo_sideral_gm
    gmst = tempo_sideral_gm(dt_utc)
    lst = norm360(gmst + longitude)  # tempo sideral local, em graus
    eps = math.radians(OBLIQUIDADE)
    ramc = math.radians(lst)
    mc = norm360(math.degrees(math.atan2(math.sin(ramc), math.cos(ramc) * math.cos(eps))))
    # Ascendente: fórmula padrão com latitude.
    lat = math.radians(latitude)
    asc = math.degrees(math.atan2(
        -math.cos(ramc),
        math.sin(ramc) * math.cos(eps) + math.tan(lat) * math.sin(eps),
    ))
    # O atan2 acima devolve o Descendente em alguns quadrantes; corrige-se:
    asc = norm360(asc + 180.0) if math.cos(ramc) > 0 else norm360(asc)
    # Verificação de quadrante: o Ascendente deve estar ~90° a leste do MC.
    if abs(norm360(asc - mc) - 90.0) > 100.0:
        asc = norm360(asc + 180.0)
    return asc, mc


def casas_placidus(dt_utc: datetime, latitude: float, longitude: float) -> list[float]:
    """Cúspides das 12 casas (Placidus, aproximação por divisão em AR).

    Método documentado: MC e Ascendente são calculados exatamente a
    partir do tempo sideral; as cúspides intermediárias (2, 3, 11, 12)
    são obtidas dividindo em terços a ascensão reta entre MC e
    Ascendente (e o arco oposto), e convertendo AR -> longitude
    eclíptica. É uma aproximação do Placidus clássico (semi-arco),
    suficiente para um projeto de portfólio, e as cúspides 1 e 10
    são exatas. Casas são apresentadas também em signos inteiros
    no módulo de astrologia helenística.
    """
    from .util import tempo_sideral_gm
    asc, mc = ascendente_meio_ceu(dt_utc, latitude, longitude)
    gmst = tempo_sideral_gm(dt_utc)
    ramc = norm360(gmst + longitude)

    def ar_para_lon(ar_graus: float) -> float:
        eps = math.radians(OBLIQUIDADE)
        ar = math.radians(ar_graus)
        # Para um ponto da eclíptica: tan(AR) = sin(lon)*cos(eps)/cos(lon)
        return norm360(math.degrees(math.atan2(math.sin(ar), math.cos(ar) * math.cos(eps))))

    def ra_de_lon(lon: float) -> float:
        eps = math.radians(OBLIQUIDADE)
        l = math.radians(lon)
        return norm360(math.degrees(math.atan2(math.sin(l) * math.cos(eps), math.cos(l))))

    ra_mc = ramc
    ra_asc = ra_de_lon(asc)
    # Arco MC -> ASC no sentido do movimento diurno (normalizado 0..360).
    arco = norm360(ra_asc - ra_mc)
    if arco > 180:
        arco -= 360.0
    # Quadrantes em AR: MC->ASC mede `arco`; ASC->IC mede 180-arco.
    # Cada quadrante é dividido em terços (aproximação Placidus por AR).
    outro = 180.0 - arco
    cuspides = [0.0] * 12
    cuspides[0] = asc                                        # casa 1
    cuspides[1] = ar_para_lon(ra_asc + outro / 3.0)           # casa 2
    cuspides[2] = ar_para_lon(ra_asc + 2 * outro / 3.0)       # casa 3
    cuspides[3] = norm360(mc + 180.0)                         # casa 4 (IC)
    cuspides[4] = ar_para_lon(ra_mc + 180.0 + arco / 3.0)     # casa 5
    cuspides[5] = ar_para_lon(ra_mc + 180.0 + 2 * arco / 3.0) # casa 6
    cuspides[6] = norm360(asc + 180.0)                        # casa 7
    cuspides[7] = ar_para_lon(ra_asc + 180.0 + outro / 3.0)   # casa 8
    cuspides[8] = ar_para_lon(ra_asc + 180.0 + 2 * outro / 3.0)  # casa 9
    cuspides[9] = mc                                          # casa 10
    cuspides[10] = ar_para_lon(ra_mc + arco / 3.0)             # casa 11
    cuspides[11] = ar_para_lon(ra_mc + 2 * arco / 3.0)         # casa 12
    return cuspides


# ---------------------------------------------------------------------------
# Camada de efemérides: interface ProvedorEfemeride
# ---------------------------------------------------------------------------
from abc import ABC, abstractmethod
from functools import lru_cache


class ProvedorEfemeride(ABC):
    """Interface: qualquer provedor devolve longitudes geocêntricas."""

    @abstractmethod
    def posicoes(self, dt_utc: datetime) -> dict[str, float]:
        """Longitudes eclípticas (graus) de Sol, Lua e planetas + nodos."""

    def ascendente_meio_ceu(self, dt_utc: datetime, latitude: float, longitude: float):
        return ascendente_meio_ceu(dt_utc, latitude, longitude)

    def casas(self, dt_utc: datetime, latitude: float, longitude: float):
        return casas_placidus(dt_utc, latitude, longitude)


class ProvedorAproximado(ProvedorEfemeride):
    """Implementação em stdlib, com cache. Nunca usa rede."""

    nome = "aproximado"

    @lru_cache(maxsize=512)
    def _posicoes_cache(self, dt_iso: str) -> tuple:
        dt = datetime.fromisoformat(dt_iso)
        pos = posicoes_planetas(dt)
        return tuple(sorted(pos.items()))

    def posicoes(self, dt_utc: datetime) -> dict[str, float]:
        return dict(self._posicoes_cache(dt_utc.isoformat()))


class ProvedorSwissEphemeris(ProvedorEfemeride):
    """Adaptador para a biblioteca livre pyswisseph (Swiss Ephemeris).

    Só é usado se a biblioteca estiver instalada; caso contrário,
    levanta ImportError com mensagem clara e o chamador deve usar
    o ProvedorAproximado. Nunca instala nada nem usa rede.

    As longitudes vêm mesmo de ``swisseph.calc_ut`` (Sol, Lua,
    Mercúrio–Plutão e Nodo Norte médio; o Nodo Sul é +180°).
    Sem ficheiros de efeméride instalados, a própria biblioteca usa
    a sua teoria analítica interna (Moshier) — ainda assim mais
    precisa que a aproximação stdlib deste projeto.
    """

    nome = "swiss"

    # Ordem dos planetas da Swiss Ephemeris (constantes swe.SUN..swe.PLUTO).
    _PLANETAS_SWE = (
        ("Sol", 0), ("Lua", 1), ("Mercúrio", 2), ("Vênus", 3),
        ("Marte", 4), ("Júpiter", 5), ("Saturno", 6), ("Urano", 7),
        ("Netuno", 8), ("Plutão", 9),
    )

    def __init__(self) -> None:
        try:
            import swisseph as _swe  # type: ignore
        except ImportError as exc:
            raise ImportError(
                "pyswisseph não instalada. Instale com: pip install pyswisseph "
                "(biblioteca livre) ou use o ProvedorAproximado."
            ) from exc
        self._swe = _swe

    def posicoes(self, dt_utc: datetime) -> dict[str, float]:
        swe = self._swe
        hora = dt_utc.hour + dt_utc.minute / 60.0 + dt_utc.second / 3600.0
        jd = swe.julday(dt_utc.year, dt_utc.month, dt_utc.day, hora)
        resultado: dict[str, float] = {}
        try:
            for nome, pid in self._PLANETAS_SWE:
                valores, _flag = swe.calc_ut(jd, pid, swe.FLG_SWIEPH)
                resultado[nome] = norm360(valores[0])
            valores, _flag = swe.calc_ut(jd, swe.MEAN_NODE, swe.FLG_SWIEPH)
            nodo = norm360(valores[0])
        except Exception as exc:
            raise RuntimeError(f"Swiss Ephemeris falhou para {dt_utc.isoformat()}: {exc}") from exc
        resultado["Nodo Norte"] = nodo
        resultado["Nodo Sul"] = norm360(nodo + 180.0)
        return resultado


def obter_provedor(nome: str = "aproximado") -> ProvedorEfemeride:
    """Fábrica de provedores. 'aproximado' (padrão) ou 'swiss'."""
    if nome == "swiss":
        return ProvedorSwissEphemeris()
    return ProvedorAproximado()
