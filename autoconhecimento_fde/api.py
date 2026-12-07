"""API HTTP mínima (apenas stdlib, sem dependências).

    python -m autoconhecimento_fde.api
    GET  /saude       -> {"status": "ok"}
    GET  /sistemas    -> lista de plugins registados
    POST /calcular    -> JSON {nome, nascimento, hora?, cidade?, lat?, lon?, tz?, sexo?}
"""
from __future__ import annotations

import json
from datetime import date, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from . import motor  # noqa: F401 — regista os plugins
from .core import Pessoa, calcular_tudo, listar_sistemas


class _Handler(BaseHTTPRequestHandler):
    def _json(self, obj, status=200):
        corpo = json.dumps(obj, ensure_ascii=False, default=str).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def do_GET(self):  # noqa: N802
        if self.path == "/saude":
            self._json({"status": "ok"})
        elif self.path == "/sistemas":
            self._json(listar_sistemas())
        else:
            self._json({"erro": "rota desconhecida"}, 404)

    # Limite do corpo do POST: sem ele, um Content-Length gigante ou
    # malformado deixava o servidor sem resposta (a thread caía).
    LIMITE_CORPO = 1_000_000  # 1 MB — o cálculo só precisa de alguns campos

    def do_POST(self):  # noqa: N802
        if self.path != "/calcular":
            self._json({"erro": "rota desconhecida"}, 404)
            return
        try:
            tamanho = int(self.headers.get("Content-Length") or 0)
        except ValueError:
            self._json({"erro": "Content-Length inválido"}, 400)
            return
        if tamanho < 0 or tamanho > self.LIMITE_CORPO:
            self._json({"erro": "Content-Length inválido ou corpo demasiado grande (máx. 1 MB)"},
                       413 if tamanho > self.LIMITE_CORPO else 400)
            return
        try:
            dados = json.loads(self.rfile.read(tamanho) or b"{}")
            if not isinstance(dados, dict):
                raise ValueError("o corpo tem de ser um objeto JSON")
            y, m, d = (int(x) for x in dados["nascimento"].split("-"))
            hora = None
            if dados.get("hora"):
                hh, mm = (int(x) for x in dados["hora"].split(":"))
                hora = time(hh, mm)
            pessoa = Pessoa(nome=dados["nome"], nascimento=date(y, m, d), hora=hora,
                            timezone=dados.get("tz", -3.0),
                            latitude=float(dados.get("lat", -23.5505)),
                            longitude=float(dados.get("lon", -46.6333)),
                            cidade=dados.get("cidade", ""), pais=dados.get("pais", ""),
                            sexo=dados.get("sexo", "masculino"))
            self._json(calcular_tudo(pessoa))
        except Exception as exc:  # noqa: BLE001
            self._json({"erro": str(exc)}, 400)

    def log_message(self, *args):  # silencia logs
        pass


def servir(porta: int = 8000) -> None:
    print(f"API em http://127.0.0.1:{porta}  (GET /saude, GET /sistemas, POST /calcular)")
    ThreadingHTTPServer(("127.0.0.1", porta), _Handler).serve_forever()


if __name__ == "__main__":
    servir()
