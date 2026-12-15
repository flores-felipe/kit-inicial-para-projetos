---
tipo: guia
status: ativo
criado: 2026-01-01
tags: [guia, agentes]
---
# Como convocar os agentes
Os agentes **não aparecem sozinhos**: quem trabalha no projeto precisa chamá-los nos momentos certos. No Claude Code, cada um é um subagente em `.claude/agents/`; as fichas e cadernos moram em `20-Agentes`.

## Procedimento (3 passos)
1. **Ler** a ficha do agente e o caderno dele.
2. **Agir naquele papel**, só dentro do que a ficha diz. Quem escreveu o código não é quem revisa.
3. **Registrar** em `00-Inbox/Sinais/AAAA-MM-DD - <Projeto>.md`: `- **VERDE** [Agente: <Nome>] resultado` (use `python ferramentas/sinais.py`).

## Regra permanente: Revisor + Guardião antes de todo push
1. [[Revisor de Código]] revisa o que mudou e dá VERDE/AMARELO/VERMELHO.
2. [[Guardião de segurança]] varre o diff atrás de segredos e dados pessoais.
3. Os dois entram no sinal do dia **antes** do commit. VERMELHO bloqueia; AMARELO só segue com achados corrigidos ou anotados.
4. Nunca usar `--no-verify`. O ok do dono para o push não dispensa o fluxo.

## Quando chamar quem
| Momento | Agente |
|---|---|
| Antes de commit/push | [[Guardião de segurança]] |
| Fim de cada etapa com código | [[Revisor de Código]], depois [[Testador]] |
| Antes de mostrar uma tela | [[Testador Visual]] |
| Nomes, marcas, imagens, licenças, dados de usuário | [[Jurista de Direitos Autorais e LGPD]] |
| Nota nova ou fora de lugar | [[Bibliotecário]] |
| Prova dos agentes (só a pedido do dono) | [[Banca]] |
| Estudo diário | [[Professor]] |
| Conferir o processo | [[Auditor]] |
| Fim de todo pedido | [[Economista de tokens]] |
| Mapa e prédios da cidade | [[Cartógrafo da Cidade]] |

## Regras de convivência
- Quem escreve não confere. Agente só relata e recomenda; o dono promove e dá ok a commit/push.
- Todo dado que vem do aparelho ou do navegador é conferido (formato e limites) antes do uso.
- Nada de ranking ou jogo entre pessoas sem o **servidor** guardar e calcular o que vale.
- Se o dono corrigir um agente, vira entrada no [[Caderno de ofício]] e no [[Registro de consertos]].

Ver: [[SI Brain]], [[Ciclo de evolução dos agentes]].
