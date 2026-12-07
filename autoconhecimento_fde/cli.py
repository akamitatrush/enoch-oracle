"""CLI do motor do Oráculo.

Uso:
    python -m autoconhecimento_fde --nome "Sérgio Henrique da Silva" \\
        --nascimento 1994-06-25 --hora 03:10 --cidade "São Paulo" \\
        --lat -23.5505 --lon -46.6333 --tz America/Sao_Paulo
    python -m autoconhecimento_fde --exemplo
    python -m autoconhecimento_fde --listar-sistemas
"""
from __future__ import annotations

import argparse
import json
from datetime import date, time

from .core import Pessoa, calcular_tudo, listar_sistemas
from . import motor  # noqa: F401 — regista os plugins


def exemplo() -> Pessoa:
    """Exemplo do README: Sérgio Henrique da Silva, 25/06/1994 03:10, São Paulo."""
    return Pessoa(nome="Sérgio Henrique da Silva", nascimento=date(1994, 6, 25),
                  hora=time(3, 10), timezone="America/Sao_Paulo",
                  latitude=-23.5505, longitude=-46.6333,
                  cidade="São Paulo", pais="Brasil", sexo="masculino")


def _parse_data(parser: argparse.ArgumentParser, texto: str) -> date:
    """AAAA-MM-DD estrito; erro legível em vez de traceback."""
    try:
        y, m, d = (int(x) for x in texto.split("-"))
        return date(y, m, d)
    except (ValueError, TypeError):
        parser.error(f"--nascimento inválido: {texto!r} (use AAAA-MM-DD, ex.: 1994-06-25)")


def _parse_hora(parser: argparse.ArgumentParser, texto: str) -> time:
    """HH:MM estrito; erro legível em vez de traceback."""
    try:
        hh, mm = (int(x) for x in texto.split(":"))
        return time(hh, mm)
    except (ValueError, TypeError):
        parser.error(f"--hora inválida: {texto!r} (use HH:MM, ex.: 03:10)")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Motor de autoconhecimento (gratuito, determinístico)")
    parser.add_argument("--nome", default=None)
    parser.add_argument("--nascimento", default=None, help="AAAA-MM-DD")
    parser.add_argument("--hora", default=None, help="HH:MM (opcional)")
    parser.add_argument("--cidade", default="")
    parser.add_argument("--pais", default="")
    parser.add_argument("--lat", type=float, default=-23.5505)
    parser.add_argument("--lon", type=float, default=-46.6333)
    parser.add_argument("--tz", default="America/Sao_Paulo", help="nome IANA ou desvio em horas, ex.: -3")
    parser.add_argument("--sexo", default="masculino")
    parser.add_argument("--sistema", action="append", default=None, help="filtrar por chave (repetível)")
    parser.add_argument("--exemplo", action="store_true")
    parser.add_argument("--listar-sistemas", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    if args.listar_sistemas:
        print(json.dumps(listar_sistemas(), ensure_ascii=False, indent=2))
        return 0
    if args.sistema:
        validos = {s["chave"] for s in listar_sistemas()}
        desconhecidos = [s for s in args.sistema if s not in validos]
        if desconhecidos:
            parser.error(
                "--sistema desconhecido: " + ", ".join(desconhecidos) +
                ". Use --listar-sistemas para ver as chaves válidas."
            )
    if args.exemplo:
        pessoa = exemplo()
    else:
        if not args.nome or not args.nascimento:
            parser.error("--nome e --nascimento são obrigatórios (ou use --exemplo)")
        nascimento = _parse_data(parser, args.nascimento)
        hora = _parse_hora(parser, args.hora) if args.hora else None
        try:
            tz: str | float = float(args.tz)
        except ValueError:
            tz = args.tz
        try:
            pessoa = Pessoa(nome=args.nome, nascimento=nascimento, hora=hora,
                            timezone=tz, latitude=args.lat, longitude=args.lon,
                            cidade=args.cidade, pais=args.pais, sexo=args.sexo)
        except ValueError as exc:
            parser.error(str(exc))
    resultado = calcular_tudo(pessoa, apenas=args.sistema)
    if args.json:
        print(json.dumps(resultado, ensure_ascii=False, indent=2, default=str))
    else:
        _imprimir(resultado)
    return 0


def _imprimir(resultado: dict) -> None:
    p = resultado["pessoa"]
    print(f"# {p['nome']} — {p['nascimento']} {p['hora'] or '(sem hora)'} — {p['cidade']}")
    print()
    for chave, sis in resultado["sistemas"].items():
        print(f"## {sis['nome']} [{sis['precisao']}]")
        if "erro" in sis:
            print(f"   ERRO: {sis['erro']}")
        else:
            texto = json.dumps(sis["dados"], ensure_ascii=False, indent=2, default=str)
            if len(texto) > 2000:
                print(texto[:2000])
                print("   ... (truncado — use --json para o resultado completo)")
            else:
                print(texto)
        print()
    print(resultado["nota"])


if __name__ == "__main__":
    raise SystemExit(main())
