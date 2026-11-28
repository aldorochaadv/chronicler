"""Testes v0.5.0 - segundo lote, tudo junto"""
import tempfile
from chronicler.core import ChroniclerCore

def _core(td):
    return ChroniclerCore(home=td)

def test_chips():
    with tempfile.TemporaryDirectory() as td:
        core = _core(td)
        r = core.registrar_evento("Decidimos PT canonico no Chronicler", assunto="chronicler")
        eid = r["recibo"]["id"]
        chip = core.criar_chip(eid, "decisao", "PT canonico travado")
        assert chip["chip"]["etiqueta"] == "decisao"
        lst = core.listar_chips("decisao")
        assert lst["total"] >= 1
        # EN espelho
        chip2 = core.create_chip(eid, "decision", "PT canonical locked")
        assert chip2["chip"]["etiqueta"] == "decision"

def test_conversa_inteira_costurada():
    with tempfile.TemporaryDirectory() as td:
        core = _core(td)
        core.registrar_evento("Parte 1 chronicler", assunto="chronicler")
        r2 = core.registrar_evento("Parte 2 chronicler", assunto="chronicler")
        core.criar_chip(r2["recibo"]["id"], "importante", "ponto chave")
        conv = core.conversa_inteira("chronicler")
        assert conv["total_eventos"] >= 2
        assert "Parte 1" in conv["conversa_costurada"]
        assert "[CHIP: importante]" in conv["conversa_costurada"]
        assert core.full_conversation("chronicler")["total_eventos"] >= 2

def test_retorno_ao_tema():
    with tempfile.TemporaryDirectory() as td:
        core = _core(td)
        core.registrar_evento("Vamos fechar v0.5.0 hoje?", assunto="chronicler")
        ret = core.retorno_ao_tema("chronicler")
        assert ret["encontrado"] is True
        assert "Voltamos para chronicler" in ret["fala_natural"]
        assert core.return_to_topic("chronicler")["encontrado"] is True

def test_escuta_seletiva():
    with tempfile.TemporaryDirectory() as td:
        core = _core(td)
        assert core.escuta_seletiva("kkk")["escutar"] is False
        assert core.escuta_seletiva("ok")["escutar"] is False
        assert core.escuta_seletiva("Decidimos que PT e canonico no Chronicler e vamos versionar")["escutar"] is True
        assert core.selective_listening("Preciso fechar o contrato ate amanha")["escutar"] is True

def test_pergunta_natural_como_gatilho():
    with tempfile.TemporaryDirectory() as td:
        core = _core(td)
        core.registrar_evento("Chronicler usa PT canonico", assunto="chronicler")
        g = core.pergunta_natural_como_gatilho("Como ficou o Chronicler?")
        assert g["eh_pergunta"] is True
        assert g["gatilho_acionado"] is True
        assert "sussurro" in g
        nao = core.pergunta_natural_como_gatilho("Boa tarde, tudo bem")
        assert nao["gatilho_acionado"] is False
        assert core.natural_question_trigger("Quando fechamos a v0.5.0?")["gatilho_acionado"] is True

def test_segundo_lote_junto():
    with tempfile.TemporaryDirectory() as td:
        core = _core(td)
        # Fluxo completo: escuta -> captura -> chip -> costura -> retorno -> pergunta
        msg = "Decidimos fechar v0.5.0 hoje no privado com conversa real?"
        esc = core.escuta_seletiva(msg)
        assert esc["escutar"] is True
        r = core.registrar_evento(msg, assunto="chronicler")
        core.criar_chip(r["recibo"]["id"], "decisao", "v0.5.0 no privado")
        conv = core.conversa_inteira("chronicler")
        assert conv["total_chips"] >= 1
        ret = core.retorno_ao_tema("chronicler")
        assert ret["encontrado"] is True
        g = core.pergunta_natural_como_gatilho("Como ficou o Chronicler?")
        assert g["gatilho_acionado"] is True