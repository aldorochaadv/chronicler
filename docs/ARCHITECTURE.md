# Arquitetura - Chronicler
## Base declarada: Hindsight como dependência
Motor de investigação baseado no Hindsight, MIT, auto-hospedado, usado como dependência externa. Não copiamos o código do Hindsight.
Adaptador: src/chronicler/adapters/hindsight.py, código nosso, só conversa com a API do Hindsight.
## As três camadas
1. Registro original: ID estável, origem, conversa, papel do autor, ordem, horário da fonte, referência a anexos autorizados.
2. Estado reconstruído: decisões, preferências, pendências, correções, cada item aponta para a fonte. Dito, sugerido, aprovado e formalizado são quatro coisas diferentes.
3. Contexto de trabalho: visão pronta e versionada por assunto, montada antes da resposta, não na hora da pergunta.
## Supervisor: obrigação verificável
Evento gera obrigação registrada, contramedida e verificação. Correção vira teste de regressão em sessão limpa. Se a sessão limpa ainda traz a versão antiga como vigente, o reparo não passou.
## API é para integração local, não para vigiar quem usa
API não é telemetria. API é a porta de entrada. Seu agente chama, o serviço responde, tudo na sua máquina. Nada sai para o criador.
API do Chronicler roda local, na instância do dono: retomar, buscar, ler_fonte, cobertura. Via MCP e FastAPI local.
Telemetria é desligada por padrão. Se um dia existir, será opt-in, transparente e documentada, nunca com conteúdo da memória. Adoção se mede por sinais públicos: stars, forks, downloads, Issues, Discussions.
