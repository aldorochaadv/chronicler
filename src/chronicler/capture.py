import hashlib
import uuid
import time

def capturar_original(texto, origem, papel_autor="desconhecido"):
    texto_norm = texto.strip()
    h = hashlib.sha256(texto_norm.encode("utf-8")).hexdigest()
    recibo_id = str(uuid.uuid4())
    return {
        "id": recibo_id,
        "recibo": recibo_id,
        "hash_sha256": h,
        "origem": origem,
        "papel_autor": papel_autor,
        "texto_original": texto,
        "criado_em": time.time(),
        "status": "preservado",
    }

def verificar_recibo(registro, texto_atual):
    h = hashlib.sha256(texto_atual.strip().encode("utf-8")).hexdigest()
    return h == registro["hash_sha256"]
