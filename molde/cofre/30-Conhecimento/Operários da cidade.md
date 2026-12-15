---
tipo: conhecimento
status: ativo
criado: 2026-01-01
tags: [operarios, automacao]
---
# Operários da cidade
Duas camadas de trabalhadores:
- **Agentes** (os que pensam): estudam, fazem prova, revisam, recomendam. Ver [[Como convocar os agentes]].
- **Operários** (os que fazem): scripts que rodam sozinhos, sem "pensar". Moram em `ferramentas/`.

O **Capataz** é `ferramentas/rotina.py`: chama os operários em ordem, anota falhas em `dados-operacao/rotina.log` e segue.

## Regras de todo operário
1. Faz uma coisa só, sempre do mesmo jeito.
2. Só lê o cofre e os projetos; escreve só em `dados-operacao` ou na própria nota.
3. **Nunca** faz commit, push, download, coisa pública nem apaga algo.
4. **Nunca decide**: avisa (VERDE, AMARELO, VERMELHO); quem decide é o dono.
5. Falha não para a fila.
6. Nada pessoal: passa pelo filtro de dado pessoal antes de gravar.
7. Tem um agente responsável que confere o trabalho dele.
8. Avisa nos sinais com `[Operário: Nome]` (diferente de `[Agente: Nome]`).

## Tipos
| Tipo | Função | Exemplo neste molde |
|---|---|---|
| Fiscal | confere e avisa | `verificar.py`, `varredura_segredos.py` |
| Relator | escreve relatórios | `consumo.py relatorio` |
| Mensageiro | leva avisos de um lugar a outro | `sinais.py` |
| Coletor | busca dados e guarda em número | `consumo.py registrar` |
| Escrivão | cria as notas do dia | `jornal.py criar` |

Ver [[SI Brain]], [[Jornal matinal dos agentes]].
