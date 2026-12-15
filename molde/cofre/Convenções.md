---
tipo: guia
status: ativo
criado: 2026-01-01
tags: [guia]
---
# Convenções do cofre
| Pasta | Conteúdo |
|---|---|
| `00-Inbox` | Entrada rápida: `Sinais/` (um por projeto por dia) e `Jornal/` |
| `10-Projetos` | Uma nota por projeto (vira um prédio na cidade) |
| `20-Agentes` | Uma nota por agente (vira um morador) e `Cadernos/` |
| `30-Conhecimento` | Notas atômicas: regras, métodos, aprendizados |
| `40-Decisoes` | Decisões importantes, numeradas (ADR curtas) |
| `50-Provas` | Provas; o gabarito fica em `_gabaritos`, que o agente avaliado não lê |
| `60-Avaliacoes` | Pareceres da Banca, uma pasta por agente |
| `70-Auditoria` | Relatórios do Auditor |
| `90-Templates` | Modelos para criar notas novas |

## Regras
1. Toda nota tem cabeçalho (frontmatter) com `tipo`, `status` e `criado`. A cidade lê esses campos.
2. Uma ideia por nota em `30-Conhecimento`; nota longa vira várias ligadas por links (colchetes duplos).
3. Toda nota aponta para pelo menos uma outra (projeto, agente ou conhecimento).
4. **Nunca guardar segredos** (senhas, chaves, `.env`) nem dados pessoais de ninguém.
5. Decisão importante vira nota em `40-Decisoes`, mesmo que curta.

## Campos
- `tipo`: projeto | agente | conhecimento | decisao | hub | guia | sinal | prova | parecer | jornal
- `status`: ideia | proposta | ativo | pausado | concluido | arquivado (agentes: matriculado | estudando | aprovado | formado | reprovado)
- Projetos: `codigo` (nome da pasta do código), `etapa` (ex.: `2/5`), `agente_ativo`
- Agentes: `especialidade`, `promocao`, `nota_banca`. `formado` exige `promocao: ok do dono em AAAA-MM-DD`.
- Qualquer nota: `nome_na_cidade` troca o nome da etiqueta na cidade.

Conferir tudo: `python ferramentas/verificar.py`. Ver [[SI Brain]].
