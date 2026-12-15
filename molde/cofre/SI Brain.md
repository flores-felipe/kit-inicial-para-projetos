---
tipo: hub
status: ativo
criado: 2026-01-01
nome_na_cidade: SI Brain
tags: [hub]
---
# SI Brain
O hub da cidade (a pirâmide no centro). O SI Brain **controla, integra e supervisiona**; não decide.

- **Vê:** os sinais de cada projeto (`00-Inbox/Sinais`) e as fichas em `10-Projetos`.
- **Registra:** cada convocação de agente é uma linha `- **COR** [Agente: Nome] resultado` no sinal do dia.
- **Cobra:** projeto sem nenhuma convocação em 3 dias, ou commit pendente sem linha do Guardião, vira AMARELO.
- **Integra:** o que um agente aprende num projeto vai para o caderno dele e vale nos outros, com aprovação do dono.
- **Aloca:** quando um agente ajudaria (ex.: Revisor antes de um push), escreve `- **AMARELO** [SI Brain: alocar <Agente>] motivo` no sinal do projeto.
- **Decide:** só o dono (promoção de agentes, commit, push, qualquer coisa pública).

Ver: [[Como convocar os agentes]], [[Operários da cidade]], [[Convenções]]. Cada projeto aponta para o SI Brain (é assim que ele aparece ligado no grafo).
