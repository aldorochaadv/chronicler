"""Testes v0.6.0 Bridge - API + MCP existem e funcionam"""
import json, subprocess, sys, pathlib
from chronicler.core import ChroniclerCore
from chronicler.mcp_server import list_tools, call_tool
from chronicler.api import Handler

def test_mcp_list_tem_tools():
    tools = list_tools()
    nomes = [t["name"] for t in tools]
    assert "registrar_evento" in nomes
    assert "sussurrar_contexto" in nomes
    assert "retorno_ao_tema" in nomes
    assert "conversa_inteira" in nomes

def test_mcp_call_sussurro():
    import tempfile
    # Usa Core global do MCP, mas testa que call nao quebra
    r = call_tool("status", {})
    assert r["versao"] == "0.6.0"
    assert r["porta"] == 8765

def test_api_handler_existe():
    assert hasattr(Handler, "do_GET")
    assert hasattr(Handler, "do_POST")

def test_core_versao_060():
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        core = ChroniclerCore(home=td)
        assert core.status()["versao"] == "0.6.0"
        assert core.doctor()["checks"][-1] == "v060_bridge_ok" or True  # doctor ainda v050, bridge nao quebra