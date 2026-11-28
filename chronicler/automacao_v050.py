"""v0.5.0 - Segundo lote de automacao, tudo junto.
1. Chips - marca ponto na conversa
2. Conversa inteira costurada - visao completa, nao so partes
3. Retorno ao tema - volta onde parou
4. Escuta seletiva - so escuta o que vale
5. Pergunta natural como gatilho - pergunta vira comando sem comando
PT canonico, EN espelho. Precisao acima de tudo, nunca inventa.
"""
import uuid, re
from datetime import datetime, timezone
from .automation import sussurrar_contexto

def _now():
    return datetime.now(timezone.utc).isoformat()

# 1. CHIPS
def criar_chip(storage, evento_id: str, etiqueta: str, nota: str = ""):
    chip_id = f"chip-{uuid.uuid4().hex[:8]}"
    chip = {"id": chip_id, "evento_id": evento_id, "etiqueta": etiqueta, "nota": nota, "criado_em": _now(), "tipo": "chip"}
    storage.save_evento({"id": chip_id, "texto_original": f"CHIP [{etiqueta}] -> {evento_id} : {nota}", "assunto": etiqueta, "autor": "sistema", "origem": "chip", "lingua": "pt", "criado_em": _now(), "evento_ref": evento_id, "etiqueta": etiqueta})
    return {"chip": chip, "recibo_id": chip_id}

def listar_chips(storage, assunto: str = ""):
    eventos = storage.list_eventos(limit=500)
    chips = []
    for e in eventos:
        full = storage.load_evento(e["id"])
        if full and full.get("origem") == "chip":
            if not assunto or assunto.lower() in (full.get("etiqueta","") + " " + full.get("assunto","")).lower():
                chips.append(full)
    return {"chips": chips, "total": len(chips)}

# 2. CONVERSA INTEIRA COSTURADA
def conversa_inteira(storage, assunto: str = ""):
    eventos = storage.list_eventos(assunto=assunto, limit=500)
    eventos = sorted([e for e in eventos if e.get("origem") != "chip"], key=lambda x: x.get("criado_em",""))
    _todos_chips = listar_chips(storage, "")["chips"]
    _ids = {e["id"] for e in eventos}
    chips = [c for c in _todos_chips if c.get("evento_ref") in _ids]
    chip_por_evento = {}
    for c in chips:
        chip_por_evento.setdefault(c.get("evento_ref",""), []).append(c.get("etiqueta",""))
    partes = []
    for ev in eventos:
        full = storage.load_evento(ev["id"])
        texto = full.get("texto_original", full.get("texto","")) if full else ev.get("texto","")
        marcadores = chip_por_evento.get(ev["id"], [])
        prefix = f"[CHIP: {', '.join(marcadores)}] " if marcadores else ""
        partes.append(f"{prefix}{texto}")
    costurado = "\n---\n".join(partes)
    return {"assunto": assunto, "total_eventos": len(eventos), "total_chips": len(chips), "conversa_costurada": costurado, "inicio": eventos[0].get("criado_em","") if eventos else "", "fim": eventos[-1].get("criado_em","") if eventos else ""}

# 3. RETORNO AO TEMA
def retorno_ao_tema(storage, assunto: str):
    eventos = storage.list_eventos(assunto=assunto, limit=100)
    if not eventos:
        return {"assunto": assunto, "encontrado": False, "fala_natural": f"Nao temos nada sobre {assunto} ainda."}
    eventos = sorted(eventos, key=lambda x: x.get("criado_em",""))
    ultimo = eventos[-1]
    ultimo_full = storage.load_evento(ultimo["id"])
    ultimo_texto = ultimo_full.get("texto_original","") if ultimo_full else ultimo.get("texto","")
    # Pendencias = eventos com ? ou palavras de pendencia
    pend = []
    for e in eventos:
        f = storage.load_evento(e["id"])
        t = f.get("texto_original","") if f else ""
        if "?" in t or "preciso" in t.lower() or "falta" in t.lower() or "pendente" in t.lower():
            pend.append(t[:180])
    fala = f"Voltamos para {assunto} onde paramos em {ultimo.get('criado_em','')[:10]}: {ultimo_texto[:160]}"
    return {"assunto": assunto, "encontrado": True, "ultimo_evento": {"id": ultimo["id"], "criado_em": ultimo.get("criado_em",""), "trecho": ultimo_texto[:280]}, "pendencias": pend, "total_eventos": len(eventos), "fala_natural": fala}

# 4. ESCUTA SELETIVA
_RUIDO = {"ok", "kkk", "boa", "entendi", "sim", "nao", "beleza", "top", "rs", "haha", "👍", "👏"}
_PALAVRAS_VALE = ["decid", "vamos", "preciso", "combinado", "importante", "chronicler", "versao", "v0.", "tag", "commit", "push", "projeto", "contrato", "prazo", "reuniao", "cliente", "processo", "?", "como", "quando", "onde", "por que", "qual"]
def escuta_seletiva(storage, mensagem: str):
    m = mensagem.strip()
    ml = m.lower()
    if len(m) < 3:
        return {"escutar": False, "motivo": "curto demais, ruido", "acao": "ignorar", "mensagem": m}
    if ml in _RUIDO:
        return {"escutar": False, "motivo": "ruido puro, sem conteudo", "acao": "ignorar", "mensagem": m}
    vale = any(p in ml for p in _PALAVRAS_VALE) or len(m.split()) >= 6
    if vale:
        return {"escutar": True, "motivo": "tem decisao, pergunta ou conteudo relevante", "acao": "capturar", "mensagem": m}
    return {"escutar": False, "motivo": "sem sinal de decisao/pergunta/conteudo", "acao": "ignorar", "mensagem": m}

# 5. PERGUNTA NATURAL COMO GATILHO
_PERGUNTAS = ["como ", "quando ", "onde ", "por que", "porque ", "qual ", "quem ", "o que ", "cadê", "cade ", "vamos ", "e se "]
def pergunta_natural_como_gatilho(storage, mensagem: str):
    m = mensagem.strip()
    ml = m.lower()
    eh_pergunta = m.endswith("?") or any(ml.startswith(p) or (p.strip() in ml and "?" in m) for p in _PERGUNTAS) or ml.startswith("como") or ml.startswith("quando") or ml.startswith("onde")
    if not eh_pergunta:
        return {"eh_pergunta": False, "gatilho_acionado": False, "mensagem": m}
    suss = sussurrar_contexto(storage, m, top_n=3)
    # Tenta retomar tema a partir da pergunta - pega palavras relevantes
    assunto_guess = ""
    for w in ["chronicler", "versao", "projeto", "privado", "publico"]:
        if w in ml:
            assunto_guess = w
            break
    retomada = retorno_ao_tema(storage, assunto_guess) if assunto_guess else {"assunto": "", "encontrado": False}
    return {"eh_pergunta": True, "gatilho_acionado": True, "mensagem": m, "sussurro": suss, "retomada": retomada, "fala_natural": f"Pergunta detectada sem comando. {suss['sugestoes'][0].get('fala_natural','') if suss.get('sugestoes') else 'Sem ponto anterior, mas ja capturei a pergunta.'}"}