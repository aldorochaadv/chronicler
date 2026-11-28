"""Chronicler MCP Server - v0.6.0 Bridge - SERVIDOR REAL via stdio JSON-RPC.
Protocolo MCP simplificado: initialize, tools/list, tools/call.
Ferramentas expostas (PT+EN):
  registrar_evento / register_event
  sussurrar_contexto / whisper_context
  retorno_ao_tema / return_to_topic
  conversa_inteira / full_conversation
  criar_chip / create_chip
  escuta_seletiva / selective_listening
  status / doctor
Uso pelo agente (Claude, ChatGPT, etc.):
  python -m chronicler.mcp_server
  O agente manda JSON-RPC por stdin, recebe por stdout.
Exemplo tools/call:
  {"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"sussurrar_contexto","arguments":{"mensagem_atual":"Como ficou o Chronicler?"}}}
"""
import sys, json
from .core import ChroniclerCore

CORE = ChroniclerCore()

def list_tools():
    return [
        {"name": "registrar_evento", "description": "Registra evento com carimbo persona/plataforma/modo/lado/canal/link"},
        {"name": "sussurrar_contexto", "description": "Sussurra ponto anterior sem comando"},
        {"name": "retorno_ao_tema", "description": "Volta onde parou em um assunto"},
        {"name": "conversa_inteira", "description": "Costura conversa inteira com chips"},
        {"name": "criar_chip", "description": "Cria chip em um evento"},
        {"name": "escuta_seletiva", "description": "Decide se vale capturar ou ignorar como ruido"},
        {"name": "status", "description": "Status do Core"},
        {"name": "doctor", "description": "Doctor do Core"},
    ]

def call_tool(name, args):
    if name in ("registrar_evento", "register_event"):
        r = CORE.registrar_evento(args.get("texto",""), assunto=args.get("assunto",""), autor=args.get("autor","usuario"), origem=args.get("origem","mcp"))
        return r
    if name in ("sussurrar_contexto", "whisper_context"):
        return CORE.sussurrar_contexto(args.get("mensagem_atual", args.get("texto","")))
    if name in ("retorno_ao_tema", "return_to_topic"):
        return CORE.retorno_ao_tema(args.get("assunto",""))
    if name in ("conversa_inteira", "full_conversation"):
        return CORE.conversa_inteira(args.get("assunto",""))
    if name in ("criar_chip", "create_chip"):
        return CORE.criar_chip(args.get("evento_id",""), args.get("etiqueta",""), args.get("nota",""))
    if name in ("escuta_seletiva", "selective_listening"):
        return CORE.escuta_seletiva(args.get("mensagem", args.get("texto","")))
    if name == "status":
        return CORE.status()
    if name == "doctor":
        return CORE.doctor()
    return {"erro": f"tool nao encontrada: {name}"}

def main():
    for line in sys.stdin:
        line=line.strip()
        if not line:
            continue
        try:
            req=json.loads(line)
        except Exception:
            continue
        mid=req.get("id")
        method=req.get("method")
        params=req.get("params",{})
        if method=="initialize":
            resp={"jsonrpc":"2.0","id":mid,"result":{"protocolVersion":"2024-11-05","serverInfo":{"name":"chronicler","version":"0.6.0"},"capabilities":{"tools":{}}}}
        elif method=="tools/list":
            resp={"jsonrpc":"2.0","id":mid,"result":{"tools":list_tools()}}
        elif method=="tools/call":
            res=call_tool(params.get("name",""), params.get("arguments",{}))
            resp={"jsonrpc":"2.0","id":mid,"result":{"content":[{"type":"text","text":json.dumps(res,ensure_ascii=False)}]}}
        elif method=="notifications/initialized":
            continue
        else:
            resp={"jsonrpc":"2.0","id":mid,"error":{"code":-32601,"message":f"method nao encontrado: {method}"}}
        sys.stdout.write(json.dumps(resp,ensure_ascii=False)+"\n")
        sys.stdout.flush()

if __name__=="__main__":
    main()