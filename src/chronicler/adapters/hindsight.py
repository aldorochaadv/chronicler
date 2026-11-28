class HindsightAdapter:
    def __init__(self, base_url="http://localhost:8080"):
        self.base_url = base_url

    def buscar(self, consulta):
        return {
            "fonte": "hindsight",
            "base_url": self.base_url,
            "consulta": consulta,
            "resultados": [],
            "nota": "Adaptador nosso, conversa com a API do Hindsight. Nao copia codigo do Hindsight.",
        }

    def status(self):
        return {"fonte": "hindsight", "base_url": self.base_url, "status": "configurado"}
