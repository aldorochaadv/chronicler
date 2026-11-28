"""v0.4.0 - Consolidacao automatica.
Junta partes e cria visao consolidada sozinha, sem pedir.
"""
from datetime import datetime, timezone

def _now():
    return datetime.now(timezone.utc).isoformat()

def consolidar(storage, assunto: str = ""):
    eventos = storage.list_eventos(assunto=assunto, limit=100)
    # Junta trechos em ordem, sem inventar, so costura
    partes = [e.get("texto","") for e in sorted(eventos, key=lambda x: x.get("criado_em",""))]
    texto = " | ".join(partes)[:4000]
    return {"assunto": assunto, "total_eventos": len(eventos), "visao_consolidada": texto, "consolidado_em": _now(), "nota": "Costura de partes existentes, sem inventar."}