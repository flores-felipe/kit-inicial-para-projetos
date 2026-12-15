# Passo 11 - Economizar tokens, backup no GitHub e o dia a dia
## Economista de tokens
Seu plano tem limites (janela de 5 horas e semanal). No começo de cada pedido anote a % de uso da janela de 5 horas (no Claude Code, o comando `/usage` ou a tela de uso do app mostram a porcentagem; se o seu não mostrar, pule o `consumo.py`: não invente número); no fim rode:
`python ferramentas/consumo.py registrar <tipo> <% final> --projeto <nome> --inicio <% do começo>`
Tipos: visual, agentes, dados, git, nota, pergunta, pesquisa, jornal, prova, outro. O relatório funciona desde o 1º registro, mas só proponha economia depois de ~15 registros. Regra: economizar **sem baixar a qualidade**; o dono decide as propostas.

## Backup no GitHub (opcional, só com ok seu)
1. Repositório **privado**, sempre.
2. Antes de criar: Guardião + Revisor + Jurista (e `varredura_segredos.py` com VERDE).
3. Você diz "sim, crie o repositório privado e suba" **por escrito**. Só então o Claude roda `gh repo create --private` (ou você cria pelo site) e faz o primeiro commit.
4. Torná-lo público é outra decisão, só depois de nova revisão do Jurista.

## O dia a dia (o ritmo que funcionou)
- Mensagens curtas: só entrega pronta ou decisão sua; no máximo UMA pergunta por vez, com a recomendação primeiro.
- Decisão pequena e reversível: o Claude decide, avisa e você corrige se quiser.
- Decisão grande ou irreversível (apagar, publicar, gastar, push): sempre pergunta.
- Todo conserto seu a um agente vira regra no caderno dele.
- Toda decisão importante vira nota em `40-Decisoes`.

## Como saber que deu certo
- `consumo.py relatorio` lista seus registros.
- (Se fez o backup) o repositório aparece como **Private** no GitHub e `git log` mostra o commit que você autorizou.
