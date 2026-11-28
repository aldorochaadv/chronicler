from .supervisor import Supervisor

supervisor = Supervisor()

def retomar(assunto):
    return {
        "assunto": assunto,
        "obrigacoes_abertas": len(supervisor.obrigacoes_abertas()),
        "nota": "Visao pronta por assunto, versionada, montada antes da resposta.",
    }

def buscar(consulta):
    return {"consulta": consulta, "resultados": [], "fonte": "chronicler"}

def ler_fonte(fonte_id):
    return {"fonte_id": fonte_id, "texto_original": "", "nota": "Sempre volta ao original, nao ao resumo."}

def cobertura(assunto):
    return {"assunto": assunto, "cobertura": "sem dados", "lacunas": ["nenhum evento registrado ainda"]}
