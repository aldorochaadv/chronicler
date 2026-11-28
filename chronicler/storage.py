"""Chronicler Storage - PT canonico.
Guarda local, formato aberto: JSON para original + SQLite para indice.
Nunca apaga, nunca sobrescreve original. Correcao entra por cima.
"""
import json
import hashlib
import sqlite3
from pathlib import Path
from datetime import datetime, timezone

def _now_iso():
    return datetime.now(timezone.utc).isoformat()

def _hash_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()

def resolve_home(explicit=None):
    if explicit:
        return Path(explicit).expanduser()
    import os
    env = os.environ.get("CHRONICLER_HOME")
    if env:
        return Path(env).expanduser()
    return Path.home() / ".chronicler"

class Storage:
    def __init__(self, home=None):
        self.home = resolve_home(home)
        self.originais = self.home / "originais"
        self.visoes = self.home / "visoes"
        self.obrigacoes = self.home / "obrigacoes"
        self.backups = self.home / "backups"
        for p in [self.originais, self.visoes, self.obrigacoes, self.backups]:
            p.mkdir(parents=True, exist_ok=True)
        self.db_path = self.home / "chronicler.db"
        self._init_db()

    def _init_db(self):
        con = sqlite3.connect(str(self.db_path))
        cur = con.cursor()
        cur.execute("CREATE TABLE IF NOT EXISTS eventos (id TEXT PRIMARY KEY, assunto TEXT, texto TEXT, autor TEXT, origem TEXT, criado_em TEXT, hash TEXT, parte_id TEXT, lingua TEXT)")
        cur.execute("CREATE TABLE IF NOT EXISTS ligacoes (id TEXT PRIMARY KEY, de_id TEXT, para_id TEXT, motivo TEXT, criado_em TEXT)")
        cur.execute("CREATE TABLE IF NOT EXISTS partes (id TEXT PRIMARY KEY, assunto TEXT, texto TEXT, ordem INTEGER, criado_em TEXT, evento_id TEXT)")
        con.commit()
        con.close()

    def save_evento(self, evento: dict) -> dict:
        texto = evento.get("texto_original", "")
        evento["hash"] = _hash_text(texto)
        if "criado_em" not in evento:
            evento["criado_em"] = _now_iso()
        eid = evento["id"]
        fp = self.originais / f"{eid}.json"
        fp.write_text(json.dumps(evento, ensure_ascii=False, indent=2), encoding="utf-8")
        con = sqlite3.connect(str(self.db_path))
        cur = con.cursor()
        cur.execute("INSERT OR REPLACE INTO eventos (id, assunto, texto, autor, origem, criado_em, hash, parte_id, lingua) VALUES (?,?,?,?,?,?,?,?,?)",
            (eid, evento.get("assunto",""), texto, evento.get("autor",""), evento.get("origem",""), evento.get("criado_em",""), evento.get("hash",""), evento.get("parte_id",""), evento.get("lingua","pt")))
        con.commit()
        con.close()
        return evento

    def load_evento(self, eid: str):
        fp = self.originais / f"{eid}.json"
        if not fp.exists():
            return None
        return json.loads(fp.read_text(encoding="utf-8"))

    def list_eventos(self, assunto=None, limit=100):
        con = sqlite3.connect(str(self.db_path))
        con.row_factory = sqlite3.Row
        cur = con.cursor()
        if assunto:
            cur.execute("SELECT * FROM eventos WHERE assunto LIKE ? ORDER BY criado_em DESC LIMIT ?", (f"%{assunto}%", limit))
        else:
            cur.execute("SELECT * FROM eventos ORDER BY criado_em DESC LIMIT ?", (limit,))
        rows = [dict(r) for r in cur.fetchall()]
        con.close()
        return rows

    def save_ligacao(self, lig: dict):
        con = sqlite3.connect(str(self.db_path))
        cur = con.cursor()
        cur.execute("INSERT OR REPLACE INTO ligacoes (id, de_id, para_id, motivo, criado_em) VALUES (?,?,?,?,?)",
            (lig["id"], lig["de_id"], lig["para_id"], lig.get("motivo",""), lig.get("criado_em", _now_iso())))
        con.commit()
        con.close()
        return lig

    def list_ligacoes(self, evento_id=None):
        con = sqlite3.connect(str(self.db_path))
        con.row_factory = sqlite3.Row
        cur = con.cursor()
        if evento_id:
            cur.execute("SELECT * FROM ligacoes WHERE de_id=? OR para_id=?", (evento_id, evento_id))
        else:
            cur.execute("SELECT * FROM ligacoes")
        rows = [dict(r) for r in cur.fetchall()]
        con.close()
        return rows
