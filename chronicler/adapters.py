"""Chronicler Adapters - Funcao canonica de acoplar.
Todo adaptador implementa: conectar, buscar, registrar, status.
PT canonico, EN espelho. Core nao depende de nenhum adaptador.
"""
class BaseAdapter:
    nome = "base"
    def conectar(self, config=None):
        return {"adapter": self.nome, "status": "conectado", "config": bool(config)}
    def buscar(self, query: str):
        return {"adapter": self.nome, "query": query, "resultados": []}
    def registrar(self, evento: dict):
        return {"adapter": self.nome, "registrado": True, "evento_id": evento.get("id")}
    def status(self):
        return {"adapter": self.nome, "status": "ok"}

class HindsightAdapter(BaseAdapter):
    nome = "hindsight"
    def buscar(self, query: str):
        return {"adapter": "hindsight", "query": query, "resultados": [], "nota": "Hindsight opcional. Se indisponivel, Core continua."}

class ObsidianAdapter(BaseAdapter):
    nome = "obsidian"
    def buscar(self, query: str):
        return {"adapter": "obsidian", "query": query, "resultados": [], "nota": "Espelho, nao primario."}

ADAPTERS = {"hindsight": HindsightAdapter, "obsidian": ObsidianAdapter, "base": BaseAdapter}

def registrar_adaptador(nome: str, cls):
    ADAPTERS[nome] = cls
    return {"registrado": nome}

def listar_adaptadores():
    return sorted(list(ADAPTERS.keys()))
