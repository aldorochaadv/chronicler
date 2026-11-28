# ADR 0003 - Público e privado separados, ligação por versão
- Data: 2026-11-28
- Status: Aceita
## Decisão
Clone público separado, só código genérico. Clone privado separado, opcional, consome versão aprovada do público. Instância local fora dos clones. Ligação por versão, não por histórico. Nunca push do privado para o público a partir do mesmo clone.
