"""v0.4.0 - Memoria procedural: como voce faz, seu metodo.
Episodica = o que aconteceu. Semantica = conceitos. Procedural = como fazer.
"""
import uuid
from datetime import datetime, timezone

def _now():
    return datetime.now(timezone.utc).isoformat()

def registrar_procedimento(storage, nome: str, passos: list, assunto: str = ""):
    pid = f"proc-{uuid.uuid4().hex[:8]}"
    proc = {"id": pid, "nome": nome, "passos": passos, "assunto": assunto, "criado_em": _now(), "tipo": "procedimento"}
    # Salva como evento para preservar recibo e hash
    storage.save_evento({"id": pid, "texto_original": f"Procedimento {nome}: {'; '.join(passos)}", "assunto": assunto, "autor": "usuario", "origem": "procedimento", "lingua": "pt", "criado_em": _now()})
    return {"procedimento": proc, "recibo_id": pid}

def retomar_procedimento(storage, nome: str = ""):
    eventos = storage.list_eventos(assunto=nome, limit=50)
    procs = [e for e in eventos if e.get("origem") == "procedimento"]
    return {"nome": nome, "procedimentos": procs, "total": len(procs)}