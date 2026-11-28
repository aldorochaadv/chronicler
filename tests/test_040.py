"""Testes v0.5.0 - 5 incrementos, sem quebrar base"""
import tempfile
from chronicler.core import ChroniclerCore

def test_temporal_linha_do_tempo():
    with tempfile.TemporaryDirectory() as td:
        core = ChroniclerCore(home=td)
        core.registrar_evento("Primeiro ponto chronicler", assunto="chronicler")
        core.registrar_evento("Segundo ponto chronicler", assunto="chronicler")
        linha = core.linha_do_tempo("chronicler")
        assert linha["total"] >= 2

def test_procedural():
    with tempfile.TemporaryDirectory() as td:
        core = ChroniclerCore(home=td)
        r = core.registrar_procedimento("Como versionar", ["commit", "tag", "push"], assunto="chronicler")
        assert "procedimento" in r
        ret = core.retomar_procedimento("chronicler")
        assert ret["total"] >= 1

def test_busca_hibrida():
    with tempfile.TemporaryDirectory() as td:
        core = ChroniclerCore(home=td)
        core.registrar_evento("Chronicler usa PT canonico", assunto="chronicler")
        res = core.busca_hibrida("chronicler PT canonico")
        assert res["total"] >= 1

def test_consolidar():
    with tempfile.TemporaryDirectory() as td:
        core = ChroniclerCore(home=td)
        core.registrar_evento("Parte 1", assunto="teste")
        core.registrar_evento("Parte 2", assunto="teste")
        c = core.consolidar("teste")
        assert c["total_eventos"] >= 2
        assert "Parte 1" in c["visao_consolidada"]

def test_arquivar_nao_apaga():
    with tempfile.TemporaryDirectory() as td:
        core = ChroniclerCore(home=td)
        r = core.registrar_evento("Ponto para arquivar", assunto="teste")
        eid = r["recibo"]["id"]
        a = core.arquivar(eid, motivo="nao vale mais")
        assert a["arquivado"] == eid
        # Original ainda existe
        assert core.ler_fonte(eid)["recibo_ok"] is True
        lst = core.listar_arquivados()
        assert lst["total"] >= 1