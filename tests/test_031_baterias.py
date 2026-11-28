"""Testes v0.3.1 - Ja vem conectado por dentro"""
import tempfile
from chronicler.core import ChroniclerCore

def test_ja_vem_conectado_por_dentro():
    with tempfile.TemporaryDirectory() as td:
        core = ChroniclerCore(home=td)
        fontes = core.listar_fontes()
        assert "base" in fontes["acopladas"]
        assert "hindsight" in fontes["acopladas"]
        assert "obsidian" in fontes["acopladas"]
        assert core.automacao_ativa is True
        assert core.status()["versao"] == "0.3.1"

def test_doctor_verifica_adaptadores_internos():
    with tempfile.TemporaryDirectory() as td:
        core = ChroniclerCore(home=td)
        d = core.doctor()
        assert "adaptadores_internos_conectados" in d["checks"]
        assert d["ok"] is True
