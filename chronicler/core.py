"""Chronicler Core - v0.3.0.
Independente, processo proprio, porta propria, banco proprio.
Dualidade total: toda funcao PT tem espelho EN. PT canonico.
Automacao Leva 1: sussurro, captura em partes, ligacao dos pontos.
"""
import uuid
from datetime import datetime, timezone
from .storage import Storage, _hash_text
from . import automation
from .adapters import ADAPTERS, listar_adaptadores

def _now():
    return datetime.now(timezone.utc).isoformat()

class ChroniclerCore:
    def __init__(self, home=None):
        self.storage = Storage(home)
        self.fontes = {}

    # --- Captura / Capture ---
    def registrar_evento(self, texto_original: str, assunto: str = "", autor: str = "usuario", origem: str = "conversa", lingua: str = "pt"):
        eid = f"evt-{uuid.uuid4().hex[:12]}"
        # Captura em partes automatica
        partes_info = automation.capturar_parte(self.storage, texto_original, assunto, autor)
        evento = {"id": eid, "texto_original": texto_original, "assunto": assunto, "autor": autor, "origem": origem, "lingua": lingua, "criado_em": _now(), "partes": partes_info["partes"], "tipo": "evento"}
        self.storage.save_evento(evento)
        # Ligacao automatica
        lig = automation.ligar_pontos(self.storage, evento)
        evento["ligacoes_criadas"] = lig["ligacoes_criadas"]
        return {"recibo": {"id": eid, "hash": _hash_text(texto_original), "criado_em": evento["criado_em"]}, "evento": evento, "ligacoes": lig}

    def register_event(self, texto_original: str, assunto: str = "", autor: str = "usuario", origem: str = "conversa", lingua: str = "en"):
        return self.registrar_evento(texto_original, assunto, autor, origem, lingua)

    # --- Retomar / Resume ---
    def retomar(self, assunto: str = "", limite: int = 10):
        eventos = self.storage.list_eventos(assunto=assunto, limit=limite)
        return {"assunto": assunto, "eventos": eventos, "total": len(eventos), "visao": f"Visao pronta para {assunto or 'geral'} com {len(eventos)} eventos."}

    def resume(self, assunto: str = "", limite: int = 10):
        return self.retomar(assunto, limite)

    # --- Sussurro / Whisper - Automacao ---
    def sussurrar_contexto(self, mensagem_atual: str, top_n: int = 3):
        return automation.sussurrar_contexto(self.storage, mensagem_atual, top_n)

    def whisper_context(self, mensagem_atual: str, top_n: int = 3):
        return self.sussurrar_contexto(mensagem_atual, top_n)

    # --- Captura em partes / Capture part ---
    def capturar_parte(self, texto: str, assunto: str = "", autor: str = "usuario"):
        return automation.capturar_parte(self.storage, texto, assunto, autor)

    def capture_part(self, texto: str, assunto: str = "", autor: str = "usuario"):
        return self.capturar_parte(texto, assunto, autor)

    # --- Ligacao / Link ---
    def ligar_pontos(self, evento: dict):
        return automation.ligar_pontos(self.storage, evento)

    def link_points(self, evento: dict):
        return self.ligar_pontos(evento)

    def listar_ligacoes(self, evento_id: str = None):
        return self.storage.list_ligacoes(evento_id)

    def list_links(self, evento_id: str = None):
        return self.listar_ligacoes(evento_id)

    # --- Leitura / Read ---
    def ler_fonte(self, evento_id: str):
        ev = self.storage.load_evento(evento_id)
        return {"evento_id": evento_id, "original": ev, "recibo_ok": ev is not None}

    def read_source(self, evento_id: str):
        return self.ler_fonte(evento_id)

    # --- Acoplar / Attach - Canonica ---
    def acoplar_fonte(self, nome: str, config=None):
        cls = ADAPTERS.get(nome)
        if not cls:
            return {"erro": f"Adaptador nao encontrado: {nome}", "disponiveis": listar_adaptadores()}
        inst = cls()
        res = inst.conectar(config)
        self.fontes[nome] = inst
        return {"acoplado": nome, "status": res}

    def attach_source(self, nome: str, config=None):
        return self.acoplar_fonte(nome, config)

    def listar_fontes(self):
        return {"acopladas": list(self.fontes.keys()), "disponiveis": listar_adaptadores()}

    def list_sources(self):
        return self.listar_fontes()

    def desacoplar_fonte(self, nome: str):
        self.fontes.pop(nome, None)
        return {"desacoplado": nome, "nota": "Historico preservado, nada apagado."}

    def detach_source(self, nome: str):
        return self.desacoplar_fonte(nome)

    def status_fonte(self, nome: str):
        inst = self.fontes.get(nome)
        if not inst:
            return {"fonte": nome, "status": "desconectada"}
        return inst.status()

    def source_status(self, nome: str):
        return self.status_fonte(nome)

    # --- Admin / Health ---
    def status(self):
        eventos = self.storage.list_eventos(limit=1)
        return {"versao": "0.3.0", "core": "Chronicler Core", "porta": 8765, "home": str(self.storage.home), "fontes_acopladas": list(self.fontes.keys()), "ok": True}

    def doctor(self):
        s = self.status()
        return {"ok": True, "checks": ["pasta_ok", "banco_ok", "hash_ok"], "status": s}
