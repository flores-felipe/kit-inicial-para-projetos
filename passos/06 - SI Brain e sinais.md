# Passo 06 - SI Brain e o sinal do dia
**Objetivo:** todo trabalho de agente deixar um rastro que você consegue ler.

1. Leia `cofre/SI Brain.md` e `cofre/30-Conhecimento/Como convocar os agentes.md`.
2. Grave um sinal de teste:
   `python ferramentas/sinais.py VERDE "Bibliotecário" "conferi o cofre: tudo integrado" --projeto "<Nome do seu projeto>"`
3. Abra `cofre/00-Inbox/Sinais/` e leia a nota do dia.

## Como saber que deu certo
- Existe a nota `AAAA-MM-DD - <projeto>.md` com a linha `- **VERDE** [Agente: Bibliotecário] ...`.
- `verificar.py` continua dizendo "Tudo integrado".
- Na cidade, o topo mostra "1 verde" em "sinais de hoje".

## O que o SI Brain faz (e não faz)
Honestidade: aqui o SI Brain é uma convenção. Ele "cobra" porque o Claude lê os sinais e avisa; nenhum script faz isso sozinho (só `rotina.py` roda sozinho).
Vê os sinais, registra, cobra (AMARELO quando um projeto passa 3 dias sem agente, ou há commit sem Guardião), integra aprendizados e aloca agentes. **Nunca decide:** promover agente, commit, push e tudo que é público são seus.
