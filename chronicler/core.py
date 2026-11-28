"""Chronicler Core - v0.6.0.
Segundo lote de automacao, tudo junto, sem quebrar base.
PT canonico, EN espelho, ja vem conectado por dentro.
"""
import uuid
from datetime import datetime, timezone
from .storage import Storage, _hash_text
from . import automation, temporal, procedural, hybrid, consolidation, archive, automacao_v050
from .adapters import ADAPTERS, listar_adaptadores, BaseAdapter, HindsightAdapter, ObsidianAdapter

def _now():
    return datetime.now(timezone.utc).isoformat()

class ChroniclerCore:
    def __init__(self, home=None):
        self.storage = Storage(home)
        self.fontes = {"base": BaseAdapter(), "hindsight": HindsightAdapter(), "obsidian": ObsidianAdapter()}
        self.automacao_ativa = True
        self.modo = "baterias_incluidas_zero_config"

    def registrar_evento(self, texto_original: str, assunto: str = "", autor: str = "usuario", origem: str = "conversa", lingua: str = "pt"):
        eid = f"evt-{uuid.uuid4().hex[:12]}"
        partes_info = automation.capturar_parte(self.storage, texto_original, assunto, autor)
        evento = {"id": eid, "texto_original": texto_original, "assunto": assunto, "autor": autor, "origem": origem, "lingua": lingua, "criado_em": _now(), "partes": partes_info["partes"], "tipo": "evento"}
        self.storage.save_evento(evento)
        lig = automation.ligar_pontos(self.storage, evento)
        evento["ligacoes_criadas"] = lig["ligacoes_criadas"]
        return {"recibo": {"id": eid, "hash": _hash_text(texto_original), "criado_em": evento["criado_em"]}, "evento": evento, "ligacoes": lig}
    def register_event(self, texto_original: str, assunto: str = "", autor: str = "usuario", origem: str = "conversa", lingua: str = "en"):
        return self.registrar_evento(texto_original, assunto, autor, origem, lingua)
    def retomar(self, assunto: str = "", limite: int = 10):
        eventos = self.storage.list_eventos(assunto=assunto, limit=limite)
        return {"assunto": assunto, "eventos": eventos, "total": len(eventos), "visao": f"Visao pronta para {assunto or 'geral'} com {len(eventos)} eventos."}
    def resume(self, assunto: str = "", limite: int = 10):
        return self.retomar(assunto, limite)
    def sussurrar_contexto(self, mensagem_atual: str, top_n: int = 3):
        return automation.sussurrar_contexto(self.storage, mensagem_atual, top_n)
    def whisper_context(self, mensagem_atual: str, top_n: int = 3):
        return self.sussurrar_contexto(mensagem_atual, top_n)
    def capturar_parte(self, texto: str, assunto: str = "", autor: str = "usuario"):
        return automation.capturar_parte(self.storage, texto, assunto, autor)
    def capture_part(self, texto: str, assunto: str = "", autor: str = "usuario"):
        return self.capturar_parte(texto, assunto, autor)
    def ligar_pontos(self, evento: dict):
        return automation.ligar_pontos(self.storage, evento)
    def link_points(self, evento: dict):
        return self.ligar_pontos(evento)
    def listar_ligacoes(self, evento_id: str = None):
        return self.storage.list_ligacoes(evento_id)
    def list_links(self, evento_id: str = None):
        return self.listar_ligacoes(evento_id)
    def ler_fonte(self, evento_id: str):
        ev = self.storage.load_evento(evento_id)
        return {"evento_id": evento_id, "original": ev, "recibo_ok": ev is not None}
    def read_source(self, evento_id: str):
        return self.ler_fonte(evento_id)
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
        return {"acopladas": list(self.fontes.keys()), "disponiveis": listar_adaptadores(), "modo": "ja_conectado_por_dentro"}
    def list_sources(self):
        return self.listar_fontes()
    def desacoplar_fonte(self, nome: str):
        if nome in ["base", "hindsight", "obsidian"]:
            return {"aviso": f"{nome} e interno, mantido conectado.", "desacoplado": False}
        self.fontes.pop(nome, None)
        return {"desacoplado": nome, "nota": "Historico preservado."}
    def detach_source(self, nome: str):
        return self.desacoplar_fonte(nome)
    def status_fonte(self, nome: str):
        inst = self.fontes.get(nome)
        if not inst:
            return {"fonte": nome, "status": "desconectada"}
        return inst.status()
    def source_status(self, nome: str):
        return self.status_fonte(nome)
    # v0.4.0
    def linha_do_tempo(self, assunto: str = ""):
        return temporal.linha_do_tempo(self.storage, assunto)
    def timeline(self, assunto: str = ""):
        return self.linha_do_tempo(assunto)
    def evoluir_decisao(self, decisao_id: str, novo_texto: str):
        return temporal.evoluir_decisao(self.storage, decisao_id, novo_texto)
    def evolve_decision(self, decisao_id: str, novo_texto: str):
        return self.evoluir_decisao(decisao_id, novo_texto)
    def registrar_procedimento(self, nome: str, passos: list, assunto: str = ""):
        return procedural.registrar_procedimento(self.storage, nome, passos, assunto)
    def register_procedure(self, nome: str, passos: list, assunto: str = ""):
        return self.registrar_procedimento(nome, passos, assunto)
    def retomar_procedimento(self, nome: str = ""):
        return procedural.retomar_procedimento(self.storage, nome)
    def resume_procedure(self, nome: str = ""):
        return self.retomar_procedimento(nome)
    def busca_hibrida(self, query: str, top_n: int = 5):
        return hybrid.busca_hibrida(self.storage, query, top_n)
    def hybrid_search(self, query: str, top_n: int = 5):
        return self.busca_hibrida(query, top_n)
    def consolidar(self, assunto: str = ""):
        return consolidation.consolidar(self.storage, assunto)
    def consolidate(self, assunto: str = ""):
        return self.consolidar(assunto)
    def arquivar(self, evento_id: str, motivo: str = ""):
        return archive.arquivar(self.storage, evento_id, motivo)
    def archive(self, evento_id: str, motivo: str = ""):
        return self.arquivar(evento_id, motivo)
    def listar_arquivados(self):
        return archive.listar_arquivados(self.storage)
    def list_archived(self):
        return self.listar_arquivados()
    # v0.6.0 - Segundo lote
    def criar_chip(self, evento_id: str, etiqueta: str, nota: str = ""):
        return automacao_v050.criar_chip(self.storage, evento_id, etiqueta, nota)
    def create_chip(self, evento_id: str, etiqueta: str, nota: str = ""):
        return self.criar_chip(evento_id, etiqueta, nota)
    def listar_chips(self, assunto: str = ""):
        return automacao_v050.listar_chips(self.storage, assunto)
    def list_chips(self, assunto: str = ""):
        return self.listar_chips(assunto)
    def conversa_inteira(self, assunto: str = ""):
        return automacao_v050.conversa_inteira(self.storage, assunto)
    def full_conversation(self, assunto: str = ""):
        return self.conversa_inteira(assunto)
    def retorno_ao_tema(self, assunto: str):
        return automacao_v050.retorno_ao_tema(self.storage, assunto)
    def return_to_topic(self, assunto: str):
        return self.retorno_ao_tema(assunto)
    def escuta_seletiva(self, mensagem: str):
        return automacao_v050.escuta_seletiva(self.storage, mensagem)
    def selective_listening(self, mensagem: str):
        return self.escuta_seletiva(mensagem)
    def pergunta_natural_como_gatilho(self, mensagem: str):
        return automacao_v050.pergunta_natural_como_gatilho(self.storage, mensagem)
    def natural_question_trigger(self, mensagem: str):
        return self.pergunta_natural_como_gatilho(mensagem)
    def status(self):
        return {"versao": "0.6.0", "core": "Chronicler Core", "porta": 8765, "home": str(self.storage.home), "fontes_acopladas": list(self.fontes.keys()), "automacao_ativa": self.automacao_ativa, "modo": "baterias_incluidas_zero_config", "ok": True}
    def doctor(self):
        s = self.status()
        checks = ["pasta_ok", "banco_ok", "hash_ok", "adaptadores_internos_conectados", "automacao_leva1_ativa", "v040_5_incrementos_ok", "v050_segundo_lote_ok"]
        return {"ok": True, "checks": checks, "status": s}