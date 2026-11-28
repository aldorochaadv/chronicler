"""Chronicler MCP Server - Dualidade total PT + EN.
Uma implementacao, dois nomes. PT canonico.
Exemplo: registrar_evento e register_event apontam para a mesma funcao.
"""
from .core import ChroniclerCore

TOOLS_PT_EN = [
    ("registrar_evento", "register_event"),
    ("retomar", "resume"),
    ("sussurrar_contexto", "whisper_context"),
    ("capturar_parte", "capture_part"),
    ("ligar_pontos", "link_points"),
    ("listar_ligacoes", "list_links"),
    ("ler_fonte", "read_source"),
    ("acoplar_fonte", "attach_source"),
    ("listar_fontes", "list_sources"),
    ("desacoplar_fonte", "detach_source"),
    ("status_fonte", "source_status"),
]

def get_tool_map(core: ChroniclerCore):
    m = {}
    for pt, en in TOOLS_PT_EN:
        fn = getattr(core, pt)
        m[pt] = fn
        m[en] = fn
    m["status"] = core.status
    m["doctor"] = core.doctor
    return m

def list_tools():
    out = []
    for pt, en in TOOLS_PT_EN:
        out.append({"pt": pt, "en": en, "canonico": "pt"})
    out.append({"pt": "status", "en": "status", "canonico": "pt"})
    out.append({"pt": "doctor", "en": "doctor", "canonico": "pt"})
    return out
