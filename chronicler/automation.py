"""Chronicler Automation - Leva 1 travada.
1. Sussurro automatico - sussurrar_contexto / whisper_context
2. Captura em partes - capturar_parte / capture_part
3. Ligacao dos pontos - ligar_pontos / link_points
PT canonico, EN espelho. Nenhum comando manual exigido do usuario.
"""
import re
import uuid
from datetime import datetime, timezone

def _now():
    return datetime.now(timezone.utc).isoformat()

def _tokens(text: str):
    text = text.lower()
    toks = re.findall(r"[a-z0-9\u00e0-\u00fc]+", text)
    stop = {"de","do","da","em","o","a","os","as","um","uma","que","para","com","e","ou","se","na","no","por","ao"}
    return [t for t in toks if t not in stop and len(t) > 2]

def _score(a: str, b: str) -> float:
    ta = set(_tokens(a))
    tb = set(_tokens(b))
    if not ta or not tb:
        return 0.0
    inter = ta & tb
    return len(inter) / max(1, min(len(ta), len(tb)))

def capturar_parte(storage, texto: str, assunto: str = "", autor: str = "usuario") -> dict:
    # Quebra simples e auditavel: por troca de assunto via linhas, ou bloco unico.
    # Regra: linhas vazias ou marcadores de decisao dividem partes, sem inventar.
    linhas = [l.strip() for l in texto.splitlines() if l.strip()]
    if not linhas:
        linhas = [texto] if texto.strip() else []
    partes = []
    buffer = []
    ordem = 1
    for linha in linhas:
        buffer.append(linha)
        is_decisao = any(k in linha.lower() for k in ["decid", "decis", "travado", "travada", "obrigacao", "prazo", "definido"])
        if is_decisao or len(buffer) >= 5:
            parte_texto = " ".join(buffer)
            pid = f"parte-{uuid.uuid4().hex[:8]}"
            partes.append({"id": pid, "assunto": assunto, "texto": parte_texto, "ordem": ordem, "criado_em": _now()})
            ordem += 1
            buffer = []
    if buffer:
        parte_texto = " ".join(buffer)
        pid = f"parte-{uuid.uuid4().hex[:8]}"
        partes.append({"id": pid, "assunto": assunto, "texto": parte_texto, "ordem": ordem, "criado_em": _now()})
    return {"partes": partes, "total": len(partes)}

def sussurrar_contexto(storage, mensagem_atual: str, top_n: int = 3) -> dict:
    # Sem comando manual: busca por similaridade de tokens + assunto.
    # Retorna os 3 pontos mais parecidos, com recibo, para o agente falar natural.
    eventos = storage.list_eventos(limit=200)
    scored = []
    for ev in eventos:
        s = _score(mensagem_atual, ev.get("texto","") + " " + ev.get("assunto",""))
        if s > 0:
            scored.append((s, ev))
    scored.sort(key=lambda x: x[0], reverse=True)
    top = scored[:top_n]
    sugestoes = []
    for score, ev in top:
        sugestoes.append({
            "evento_id": ev["id"],
            "assunto": ev.get("assunto",""),
            "trecho": ev.get("texto","")[:280],
            "criado_em": ev.get("criado_em",""),
            "score": round(float(score), 3),
            "fala_natural": f"Falamos disso em {ev.get('criado_em','')[:10]} sobre {ev.get('assunto','')}.",
        })
    return {"mensagem_atual": mensagem_atual, "sugestoes": sugestoes, "total_encontrado": len(scored), "modo": "automatico_sem_comando"}

def ligar_pontos(storage, evento_novo: dict) -> dict:
    # Liga ponto novo com pontos antigos que compartilham tokens/entidades.
    # Nunca inventa ligacao: so liga se houver sobreposicao real de tokens.
    eventos = storage.list_eventos(limit=200)
    ligacoes = []
    texto_novo = evento_novo.get("texto_original","") + " " + evento_novo.get("assunto","")
    toks_novo = set(_tokens(texto_novo))
    for ev in eventos:
        if ev["id"] == evento_novo.get("id"):
            continue
        texto_antigo = ev.get("texto","") + " " + ev.get("assunto","")
        toks_antigo = set(_tokens(texto_antigo))
        comum = toks_novo & toks_antigo
        if len(comum) >= 2:
            lid = f"lig-{uuid.uuid4().hex[:8]}"
            lig = {"id": lid, "de_id": evento_novo.get("id"), "para_id": ev["id"], "motivo": f"tokens_comuns: {', '.join(sorted(list(comum))[:5])}", "criado_em": _now()}
            storage.save_ligacao(lig)
            ligacoes.append(lig)
    return {"evento_id": evento_novo.get("id"), "ligacoes_criadas": len(ligacoes), "ligacoes": ligacoes}
