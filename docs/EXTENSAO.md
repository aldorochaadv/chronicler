# Extensao do Navegador - Chronicler Bridge v0.6.0
Objetivo: Ver o chat da web, pegar link, lado, canal, e mandar para o Chronicler local.

## Como funciona
1. Voce instala a extensao no Chrome/Edge (modo desenvolvedor, carregar pasta).
2. Voce abre o chat: Meta AI, Claude, Perplexity, DeepSeek Web, ChatGPT Web.
3. A extensao le:
   - URL atual (link) -> plataforma + persona + modo Web
   - Mensagens na tela: lado direito = user/Aldo, lado esquerdo = assistant/persona
   - Como voce falou: se apertou botao microfone -> voz, se digitou -> teclado
4. A extensao manda POST http://127.0.0.1:8765/capture com {texto, persona, plataforma, modo: Web, lado, canal, link}
5. O Chronicler carimba e salva local. Nada vai para nuvem do Chronicler.

## Arquivos da extensao (em extension/)
- manifest.json - manifest v3, permissoes: activeTab, storage, http://127.0.0.1:8765/*
- content.js - le URL, le mensagens, detecta lado por classe / role, detecta microfone vs teclado
- background.js - manda para API local

## Como instalar (dev)
1. Suba a API: python -m chronicler.cli start (ou api)
2. No Chrome: chrome://extensions -> Modo desenvolvedor -> Carregar sem compactacao -> pasta extension/
3. Abra o chat, fale/digite, veja no terminal da API: [API] POST /capture
4. Teste: curl http://127.0.0.1:8765/status

## Vigia App Windows (v0.8.0, mesma ponte)
- Le janela ativa + processo via psutil / pywin32
- Se tem link -> Web. Se tem janela sem link -> App. Ex: Dino DeepSeek Web vs Dino DeepSeek App.
- Manda POST /capture igual a extensao, com modo: App, link: "" , janela: "DeepSeek"