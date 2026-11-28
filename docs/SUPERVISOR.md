# Supervisor - Chronicler

Fluxo: evento, obrigacao, contramedida, verificacao.

1. Evento: mensagem aceita vira evento registrado, com original preservado e recibo.
2. Obrigacao: cada evento cria obrigacao verificavel de grava-lo. Correcao cria obrigacao de impedir que versao antiga continue como vigente.
3. Contramedida: correcao vira teste de regressao em sessao limpa.
4. Verificacao: se sessao limpa ainda traz versao antiga como vigente, reparo nao passou.

Interface de leitura MCP, local: retomar, buscar, ler_fonte, cobertura.
