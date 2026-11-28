"""v0.4.0 - Arquivamento com permissao, nunca apaga.
Arquiva o que nao vale mais, com recibo, para nao poluir sussurro.
"""
import json
from pathlib import Path

def arquivar(storage, evento_id: str, motivo: str = ""):
    ev = storage.load_evento(evento_id)
    if not ev:
        return {"erro": "evento nao encontrado", "evento_id": evento_id}
    # Marca como arquivado, nao apaga arquivo
    ev["arquivado"] = True
    ev["motivo_arquivo"] = motivo
    storage.save_evento(ev)
    return {"arquivado": evento_id, "motivo": motivo, "nota": "Original preservado, apenas marcado como arquivado."}

def listar_arquivados(storage):
    eventos = storage.list_eventos(limit=500)
    arq = []
    for e in eventos:
        full = storage.load_evento(e["id"])
        if full and full.get("arquivado"):
            arq.append(full)
    return {"arquivados": arq, "total": len(arq)}