"""Japão: Nine Star Ki (Kyusei Kigaku) + zodíaco japonês do ano.

Estrela do ano (Honmei): para anos 1900–1999, somam-se os dois
últimos dígitos, reduz-se a 1 dígito e subtrai-se de 10 (0 conta
como 9, 10 como 1). O ano começa em Risshun (~4 Fev).
Estrela do mês (Getsumei): o mês de Risshun tem estrela 8/5/2
conforme o grupo da estrela do ano (1,4,7 -> 8; 3,6,9 -> 5;
2,5,8 -> 2), e diminui 1 a cada mês.
Verificado: 1994 = 6 Metal Branco (tabela 1950–2030).
"""
from __future__ import annotations

from .modelos import Entrada

ESTRELAS = {
    1: ("1 Água Branca", "Água", "Norte"),
    2: ("2 Terra Negra", "Terra", "Sudoeste"),
    3: ("3 Madeira Jade", "Madeira", "Leste"),
    4: ("4 Madeira Verde", "Madeira", "Sudeste"),
    5: ("5 Terra Amarela", "Terra", "Centro"),
    6: ("6 Metal Branco", "Metal", "Noroeste"),
    7: ("7 Metal Vermelho", "Metal", "Oeste"),
    8: ("8 Terra Branca", "Terra", "Nordeste"),
    9: ("9 Fogo Roxo", "Fogo", "Sul"),
}
ANIMAIS_JP = ["Rato", "Boi", "Tigre", "Coelho", "Dragão", "Serpente", "Cavalo",
              "Cabra", "Macaco", "Galo", "Cão", "Porco"]


def _ano_ki(d) -> int:
    return d.year if (d.month, d.day) >= (2, 4) else d.year - 1


def _reduzir(n: int) -> int:
    while n > 9:
        n = sum(int(c) for c in str(n))
    return n


def nine_star_ki(entrada: Entrada) -> dict:
    ano = _ano_ki(entrada.nascimento)
    if 1900 <= ano <= 1999:
        base = 10
    else:
        base = 9
    s = _reduzir(sum(int(c) for c in str(ano)[-2:]))
    estrela = base - s
    if estrela == 0:
        estrela = 9
    elif estrela == 10:
        estrela = 1
    # Estrela do mês: meses a partir de Risshun (Fev = mês 1).
    grupo = {1: 8, 4: 8, 7: 8, 3: 5, 6: 5, 9: 5, 2: 2, 5: 2, 8: 2}[estrela]
    # Índice do mês no ano Ki: Fev=0 ... Jan=11.
    idx_mes = (entrada.nascimento.month - 2) % 12
    estrela_mes = ((grupo - 1 - idx_mes) % 9) + 1
    nome, elemento, direcao = ESTRELAS[estrela]
    nome_m, elem_m, _ = ESTRELAS[estrela_mes]
    return {
        "sistema": "Nine Star Ki / Kyusei Kigaku (Japonês)",
        "estrela_do_ano_honmei": {"numero": estrela, "nome": nome, "elemento": elemento, "direcao": direcao},
        "estrela_do_mes_getsumei": {"numero": estrela_mes, "nome": nome_m, "elemento": elem_m},
        "ano_ki": ano,
        "zodiaco_japones_ano": ANIMAIS_JP[(ano - 4) % 12],
    }


def calcular_todas(entrada: Entrada) -> dict:
    return {"nine_star_ki": nine_star_ki(entrada)}
