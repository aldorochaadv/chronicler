import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from chronicler.supervisor import Supervisor
from chronicler.capture import capturar_original, verificar_recibo

def test_correcao_vira_obrigacao():
    s = Supervisor()
    evento_id = s.registrar_evento("Prefiro X", origem="teste", papel_autor="usuario")
    ob = s.criar_obrigacao_para_correcao(evento_id, "Prefiro X", "Prefiro Y")
    assert ob.status == "aberta"
    assert len(s.obrigacoes_abertas()) == 1
    s.verificar(ob.id, True, "sessao limpa trouxe Y como vigente")
    assert ob.status == "verificada"
    print("test_correcao_vira_obrigacao: OK")

def test_recibo_preserva_original():
    reg = capturar_original("Texto original", origem="teste")
    assert verificar_recibo(reg, "Texto original") is True
    assert verificar_recibo(reg, "Texto alterado") is False
    print("test_recibo_preserva_original: OK")

if __name__ == "__main__":
    test_correcao_vira_obrigacao()
    test_recibo_preserva_original()
