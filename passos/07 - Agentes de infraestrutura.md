# Passo 07 - Os agentes de infraestrutura
**Objetivo:** ter um time que protege e confere o trabalho, chamado na hora certa.

| Agente | Quando | Regra de ouro |
|---|---|---|
| Guardião de segurança | antes de todo commit/push | VERMELHO bloqueia |
| Revisor de Código | fim de cada etapa com código | quem escreve não confere; só relata |
| Testador | depois do Revisor | tenta quebrar com valores que a tela não deixa |
| Testador Visual | antes de mostrar uma tela | capturas a 1366 px e 375 px |
| Bibliotecário | ao mexer no cofre | roda o verificador |
| Cartógrafo da Cidade | ao mudar prédios/mapa | confere a cidade aberta |
| Economista de tokens | fim de todo pedido | registra o consumo |

Cada um existe em dois lugares: `.claude/agents/<nome>.md` (o Claude Code os chama como subagentes) e `cofre/20-Agentes/<Nome>.md` (ficha e caderno).

## Como chamar um agente
No Claude Code, escreva em português o que quer e o nome do agente, por exemplo: "Use o subagente revisor-de-codigo para revisar ferramentas/verificar.py". O Claude abre o agente numa conversa separada e devolve o relatório dele **na sua conversa**. Para ver a lista: digite `/agents`. O resultado de cada um também deve virar uma linha no sinal do dia (o Claude roda `sinais.py`; confira abrindo a nota em `cofre/00-Inbox/Sinais/`).

**Confira que ele foi mesmo chamado.** Um agente com erro no cabeçalho é ignorado sem aviso, e o Claude faz o trabalho sozinho. Abra uma conversa nova na pasta do projeto, faça o pedido acima e veja se aparece na tela a chamada do subagente com o nome dele. Se não aparecer, confira se a pasta aberta é a do projeto e rode `python ferramentas/verificar.py`, que aponta os erros mais comuns de cabeçalho.

## Exercício
1. Peça ao Claude: "chame o Revisor de Código para revisar `ferramentas/verificar.py`".
2. Peça: "chame o Guardião de segurança e rode a varredura de segredos".
3. Cole de propósito uma falsa chave num arquivo de teste (por exemplo `senha: abc12345`), rode `python ferramentas/varredura_segredos.py`, veja o VERMELHO e **apague o teste** (peça o ok da pessoa antes de apagar, mostrando o nome do arquivo).

## Como saber que deu certo
- O Revisor devolve VERDE/AMARELO/VERMELHO com achados; o Guardião devolve a lista da varredura.
- Cada convocação aparece como linha `[Agente: ...]` no sinal do dia.
- A varredura pegou a senha falsa (prova de que funciona) e, sem ela, diz VERDE.

## O ritual de todo push (regra permanente)
Revisor → Guardião → os dois no sinal do dia → só então o commit, com o seu ok escrito. Nunca `--no-verify`.
