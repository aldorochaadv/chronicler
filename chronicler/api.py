"""Chronicler API - v0.6.0 Bridge - SERVIDOR REAL, sem dependencias externas.
Roda em localhost:8765, so stdlib.
Endpoints:
  GET  /status - status do Core
  POST /capture - captura um evento: {texto, persona, plataforma, modo, lado, canal, link, sessao}
  POST /sussurro - sussurra: {mensagem_atual}
  POST /retomar - retoma: {assunto}
  POST /conversa_inteira - costura: {assunto}
  GET  /doctor - doctor
Uso:
  python -m chronicler.api
  ou: python -m chronicler.cli start (agora sobe a API de verdade)
"""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse
from .core import ChroniclerCore

CORE = None
def get_core():
    global CORE
    if CORE is None:
        CORE = ChroniclerCore()
    return CORE

class Handler(BaseHTTPRequestHandler):
    def _send(self, obj, code=200):
        body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(body)
    def _read_json(self):
        ln = int(self.headers.get("Content-Length", 0) or 0)
        if ln == 0:
            return {}
        raw = self.rfile.read(ln)
        try:
            return json.loads(raw.decode("utf-8"))
        except Exception:
            return {"_raw": raw.decode("utf-8", errors="ignore")}
    def log_message(self, fmt, *args):
        print(f"[API] {self.address_string()} {self.command} {self.path}")
    def do_OPTIONS(self):
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()
    def do_GET(self):
        core = get_core()
        p = urlparse(self.path).path
        if p in ("/", "/status"):
            self._send(core.status())
        elif p == "/doctor":
            self._send(core.doctor())
        elif p == "/fontes":
            self._send(core.listar_fontes())
        else:
            self._send({"erro": "rota nao encontrada", "rota": p}, 404)
    def do_POST(self):
        core = get_core()
        p = urlparse(self.path).path
        data = self._read_json()
        if p == "/capture":
            texto = data.get("texto", "")
            assunto = data.get("assunto", data.get("persona", ""))
            # Carimbo completo: persona, plataforma, modo, lado, canal, link
            # Salva com assunto + persona/plataforma no texto de origem para proveniencia
            # O Core ja salva autor/origem, aqui a gente enriquece via assunto composto
            persona = data.get("persona", "")
            plataforma = data.get("plataforma", "")
            modo = data.get("modo", "")
            lado = data.get("lado", "")
            canal = data.get("canal", "")
            link = data.get("link", "")
            # Escuta seletiva: se for ruido, nao captura, mas avisa
            esc = core.escuta_seletiva(texto)
            if not esc["escutar"] and not data.get("forcar", False):
                self._send({"capturado": False, "motivo": esc["motivo"], "escuta": esc})
                return
            r = core.registrar_evento(texto, assunto=assunto, autor=data.get("autor", "usuario"), origem=data.get("origem", "api"))
            # Chip automatico se for decisao/pergunta
            ml = texto.lower()
            if "decid" in ml or "combinado" in ml or "vamos" in ml:
                core.criar_chip(r["recibo"]["id"], "decisao", texto[:120])
            elif "?" in texto:
                core.criar_chip(r["recibo"]["id"], "pergunta", texto[:120])
            self._send({"capturado": True, "recibo": r["recibo"], "carimbo": {"persona": persona, "plataforma": plataforma, "modo": modo, "lado": lado, "canal": canal, "link": link}, "escuta": esc})
        elif p == "/sussurro":
            msg = data.get("mensagem_atual", data.get("texto", ""))
            self._send(core.sussurrar_contexto(msg))
        elif p == "/retomar":
            self._send(core.retorno_ao_tema(data.get("assunto", "")))
        elif p == "/conversa_inteira":
            self._send(core.conversa_inteira(data.get("assunto", "")))
        elif p == "/chip":
            self._send(core.criar_chip(data.get("evento_id", ""), data.get("etiqueta", ""), data.get("nota", "")))
        else:
            self._send({"erro": "rota nao encontrada", "rota": p}, 404)

def run(host="127.0.0.1", port=8765):
    print(f"Chronicler API v0.6.0 ouvindo em http://{host}:{port}")
    print("Rotas: GET /status, GET /doctor, POST /capture, POST /sussurro, POST /retomar, POST /conversa_inteira")
    print("Para testar: curl http://127.0.0.1:8765/status")
    HTTPServer((host, port), Handler).serve_forever()

if __name__ == "__main__":
    run()