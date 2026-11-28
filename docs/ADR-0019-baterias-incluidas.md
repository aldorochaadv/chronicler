# ADR 0019 - Ja vem conectado por dentro, zero-config, baterias incluidas
Status: Aceito
Data: 2026-11-28
Versao: v0.3.1 - Correcao sobre v0.3.0, SemVer PATCH
Decisao: Chronicler Core ja sobe com adaptadores internos conectados: base, hindsight, obsidian. Automacao Leva 1 ja ativa. Ninguem de fora precisa conectar para usar. acoplar_fonte fica so para coisa nova externa.
Motivo: Pessoa de fora instala e usa: pip install chronicler + chronicler-core start + fala com agente dela. Memoria persistente + agente dela de forma correta, sem conectar manual.
Consequencia: Core.__init__ pre-registra fontes internas. doctor verifica adaptadores_internos_conectados. desacoplar_fonte protege internos.
