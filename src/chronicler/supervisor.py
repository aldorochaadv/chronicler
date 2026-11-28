from dataclasses import dataclass, field
import uuid
import time

@dataclass
class Obrigacao:
    id: str
    evento_id: str
    descricao: str
    contramedida: str
    status: str = "aberta"
    verificacao: str = ""
    criado_em: float = field(default_factory=lambda: time.time())

class Supervisor:
    def __init__(self):
        self.obrigacoes = {}
        self.eventos = {}

    def registrar_evento(self, texto_original, origem, papel_autor="desconhecido"):
        evento_id = str(uuid.uuid4())
        self.eventos[evento_id] = {
            "id": evento_id,
            "texto": texto_original,
            "origem": origem,
            "papel_autor": papel_autor,
            "criado_em": time.time(),
        }
        return evento_id

    def criar_obrigacao(self, evento_id, descricao, contramedida):
        obrigacao_id = str(uuid.uuid4())
        obrigacao = Obrigacao(
            id=obrigacao_id,
            evento_id=evento_id,
            descricao=descricao,
            contramedida=contramedida,
        )
        self.obrigacoes[obrigacao_id] = obrigacao
        return obrigacao

    def criar_obrigacao_para_correcao(self, evento_id, versao_antiga, versao_nova):
        descricao = f"Correcao: versao antiga nao pode continuar como vigente. Antiga: {versao_antiga} Nova: {versao_nova}"
        contramedida = "Criar teste de regressao em sessao limpa. Se sessao limpa ainda traz versao antiga como vigente, reparo nao passou."
        return self.criar_obrigacao(evento_id, descricao, contramedida)

    def verificar(self, obrigacao_id, passou, detalhe=""):
        obrigacao = self.obrigacoes[obrigacao_id]
        obrigacao.status = "verificada" if passou else "falhou"
        obrigacao.verificacao = detalhe
        return obrigacao

    def obrigacoes_abertas(self):
        return [o for o in self.obrigacoes.values() if o.status == "aberta"]
