"""Testes v0.3.0 - Automacao Leva 1 travada.
Sussurro, captura em partes, ligacao. Sem comando manual.
"""
import tempfile
from chronicler.core import ChroniclerCore

def test_captura_em_partes_quebra_por_decisao():
    with tempfile.TemporaryDirectory() as td:
        core = ChroniclerCore(home=td)
        res = core.capturar_parte("Definimos nome chronicler.\nDecidimos dualidade PT canonico.\nOutro ponto solto.", assunto="chronicler")
        assert res["total"] >= 2, "Deve quebrar em partes quando ha decisao"

def test_sussurro_sem_comando_traz_ponto():
    with tempfile.TemporaryDirectory() as td:
        core = ChroniclerCore(home=td)
        core.registrar_evento("Falamos de chronicler e dualidade PT canonico", assunto="chronicler")
        core.registrar_evento("Outro assunto sobre obsidian e segundo cerebro", assunto="obsidian")
        s = core.sussurrar_contexto("E aquele negocio de chronicler e dualidade?")
        assert s["total_encontrado"] >= 1
        assert "chronicler" in s["sugestoes"][0]["assunto"] or "chronicler" in s["sugestoes"][0]["trecho"].lower()

def test_ligacao_nao_inventa():
    with tempfile.TemporaryDirectory() as td:
        core = ChroniclerCore(home=td)
        core.registrar_evento("Chronicler usa PT canonico e EN espelho", assunto="chronicler")
        r2 = core.registrar_evento("Chronicler tambem usa PT canonico para regras", assunto="chronicler")
        assert r2["ligacoes"]["ligacoes_criadas"] >= 1, "Deve ligar pontos com tokens comuns"
        r3 = core.registrar_evento("Banana verde e abacate roxo sem relacao", assunto="aleatorio")
        # Nao exige zero, mas verifica que ligacao tem motivo real
        for lig in r3["ligacoes"]["ligacoes"]:
            assert "tokens_comuns" in lig["motivo"]

def test_dualidade_pt_en_mesma_implementacao():
    with tempfile.TemporaryDirectory() as td:
        core = ChroniclerCore(home=td)
        a = core.registrar_evento("Teste dualidade", assunto="teste")
        b = core.register_event("Teste dualidade EN", assunto="teste")
        assert a["recibo"]["id"] != b["recibo"]["id"]
        assert core.retomar("teste")["total"] >= 2
        assert core.resume("teste")["total"] >= 2
