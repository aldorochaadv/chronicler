# Versionamento - Chronicler
Versão por tag Git, SemVer: vMAJOR.MINOR.PATCH
- MAJOR: quebra compatibilidade, muda API, MCP, esquema ou regra de autoridade.
- MINOR: nova funcionalidade compatível, novo adaptador, nova regra documentada.
- PATCH: correção, doc, teste, sem mudar comportamento.
Como marcar:
git tag -a v0.2.0 -m "Log de decisões e ADR"
git push origin v0.2.0
O privado, quando existir, consome uma versão aprovada do público, por tag, não por branch solto.
