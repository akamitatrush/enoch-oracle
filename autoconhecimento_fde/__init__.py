"""Motor de autoconhecimento — cálculos determinísticos e gratuitos.

Uso em Python:
    from autoconhecimento_fde import Pessoa, calcular_tudo
    from datetime import date, time
    pessoa = Pessoa(nome="Sérgio Henrique da Silva",
                    nascimento=date(1994, 6, 25), hora=time(3, 10),
                    timezone="America/Sao_Paulo", latitude=-23.5505,
                    longitude=-46.6333, cidade="São Paulo", pais="Brasil")
    resultado = calcular_tudo(pessoa)  # um só JSON com todos os sistemas

Interpretações são simbólicas, para reflexão — não são fato científico
e não preveem emprego, saúde ou destino.
"""

__version__ = "0.3.0"

from .core import Pessoa, calcular_tudo, listar_sistemas  # noqa: E402,F401
from . import motor  # noqa: E402,F401  (regista os plugins)
