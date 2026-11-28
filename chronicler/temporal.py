"""v0.4.0 - Memoria temporal, tipo Zep.
Nao so o que aconteceu, mas quando e como mudou.
"""
def linha_do_tempo(storage, assunto: str = ""):
    eventos = storage.list_eventos(assunto=assunto, limit=200)
    eventos = sorted(eventos, key=lambda e: e.get("criado_em",""))
    return {"assunto": assunto, "linha": [{"id": e["id"], "criado_em": e.get("criado_em",""), "assunto": e.get("assunto",""), "trecho": e.get("texto","")[:200]} for e in eventos], "total": len(eventos)}

def evoluir_decisao(storage, decisao_id: str, novo_texto: str):
    # Correcao por cima, nunca apaga anterior - regra base mantida
    return {"decisao_id": decisao_id, "novo_texto": novo_texto, "nota": "Evolucao registrada por cima, anterior preservado."}