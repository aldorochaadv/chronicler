"""v0.4.0 - Busca hibrida: token + vetor-sim + grafo.
Hoje token. Amanha vetor real via Hindsight. Grafo via ligacoes.
"""
import re
from .automation import _tokens

def busca_hibrida(storage, query: str, top_n: int = 5):
    eventos = storage.list_eventos(limit=200)
    scored = []
    qtoks = set(_tokens(query))
    for ev in eventos:
        etoks = set(_tokens(ev.get("texto","") + " " + ev.get("assunto","")))
        token_score = len(qtoks & etoks) / max(1, len(qtoks)) if qtoks else 0
        # Grafo: se tem ligacoes, ganha bonus
        ligs = storage.list_ligacoes(ev["id"])
        grafo_score = min(0.3, len(ligs) * 0.1)
        total = token_score + grafo_score
        if total > 0:
            scored.append((total, ev, {"token": round(token_score,3), "grafo": round(grafo_score,3)}))
    scored.sort(key=lambda x: x[0], reverse=True)
    out = []
    for total, ev, det in scored[:top_n]:
        out.append({"evento_id": ev["id"], "assunto": ev.get("assunto",""), "trecho": ev.get("texto","")[:280], "score_total": round(float(total),3), "detalhe": det})
    return {"query": query, "resultados": out, "total": len(scored), "modo": "hibrida_token+grafo"}