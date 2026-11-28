"""
Adaptador Hindsight - Chronicler. Código nosso, só conversa com a API do Hindsight.
O Hindsight NÃO foi copiado para este repo. Base declarada em NOTICE.md.
"""
from __future__ import annotations
import os
import httpx

class HindsightAdapter:
    def __init__(self, base_url: str | None = None):
        self.base_url = base_url or os.environ.get("HINDSIGHT_URL", "http://127.0.0.1:8000")
    def health(self) -> bool:
        try:
            r = httpx.get(f"{self.base_url}/health", timeout=5.0)
            return r.status_code == 200
        except Exception:
            return False
    def search(self, query: str, limit: int = 10):
        if not query.strip():
            return []
        r = httpx.post(f"{self.base_url}/search", json={"query": query, "limit": limit}, timeout=10.0)
        r.raise_for_status()
        data = r.json()
        return data.get("results", data if isinstance(data, list) else [])
