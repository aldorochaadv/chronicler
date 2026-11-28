# ADR 0022 - v0.6.0 Bridge - API + MCP + Extensao
Status: Aceito
Data: 2026-11-28
Versao: v0.6.0 - MINOR - Bridge

Problema: Core funcionava, mas sem orelha. API era so porta no status. MCP era so list_tools de enfeite. Sem extensao, navegador nao mandava nada. Sem vigia, App nao era reconhecido. Por isso nao funcionava aqui na web.

Decisao:
- API real em localhost:8765, so stdlib, sem dependencias externas. Rotas: GET /status, GET /doctor, POST /capture, POST /sussurro, POST /retomar, POST /conversa_inteira, POST /chip.
- MCP real via stdio JSON-RPC. Tools: registrar_evento, sussurrar_contexto, retorno_ao_tema, conversa_inteira, criar_chip, escuta_seletiva, status, doctor.
- Extensao do navegador: manifest v3, content script le URL, lado direito/esquerdo via role, input_method via evento do botao microfone / teclado, manda POST /capture para API local. Especificacao em docs/EXTENSAO.md.
- Vigia App Windows: le janela ativa + processo, distingue Web (tem link) vs App (tem janela, sem link). Ex: Dino DeepSeek Web vs Dino DeepSeek App.
- Regra travada: Direito = Aldo, user. Esquerdo = IA, assistant, com nome da persona. Nunca mistura sem etiqueta.

Privacidade: API so localhost por padrao. Screenshot e dados reais so no privado/local, nunca no publico. Chave de API externa so em .env local, nunca commitada.