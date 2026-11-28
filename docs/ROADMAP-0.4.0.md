# Roadmap v0.4.0 - Mudanca total, incremento um passo adiante
Status: Planejado, nao implementado
Versao alvo: v0.4.0 - MINOR, nova funcionalidade
Base: v0.3.1 ja e a melhor em precisao, preservacao, auditoria. v0.4.0 incrementa sem quebrar base.

## 1. Memoria temporal, tipo Zep
- Grafo temporal: nao so o que aconteceu, mas quando e como mudou.
- Funcoes: linha_do_tempo / timeline, evoluir_decisao / evolve_decision

## 2. Memoria episodic + semantica + procedural
- Episodica: o que aconteceu - ja temos.
- Semantica: conceitos, definicoes - novo.
- Procedural: como voce faz, seu metodo, seu workflow - novo.
- Funcoes: registrar_procedimento / register_procedure, retomar_procedimento / resume_procedure

## 3. Busca hibrida
- Token + vetor + grafo juntos para sussurro acertar ainda mais.
- Funcoes: busca_hibrida / hybrid_search

## 4. Consolidacao automatica
- De tempos em tempos, Core junta partes e cria visao consolidada sozinha, sem pedir.
- Funcoes: consolidar / consolidate

## 5. Arquivamento com permissao, nao apagar
- Arquiva o que nao vale mais, com recibo, para nao poluir sussurro. Nunca apaga original.
- Funcoes: arquivar / archive, listar_arquivados / list_archived

## Regra
- v0.4.0 nao quebra v0.3.1. PT canonico mantido. Dualidade total mantida. Publico sem dado real mantido.
- Testes: cada incremento tem teste com dado ficticio no publico e dado real no privado.
