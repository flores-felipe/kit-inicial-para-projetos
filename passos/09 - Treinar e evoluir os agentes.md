# Passo 09 - Treinar os agentes: provas, banca e auditor
**Objetivo:** os agentes melhorarem de verdade, com medida, sem você ser enganado por nota inflada.

## Os papéis
- **Professor** escreve provas e fichas. **Banca** corrige com a rubrica. **Auditor** confere o processo. Quem escreve a prova não a corrige; quem corrige não promove.
- **Só você promove** (`formado`), por escrito, na ficha do agente.

## O ciclo (leia `30-Conhecimento/Ciclo de evolução dos agentes.md`)
prova → parecer com nota por critério → estudo dos erros → caderno de ofício → prova nova com perguntas novas → nível seguinte.

## Primeira prova (exercício)
1. Escolha UM agente (comece pelo Bibliotecário).
2. Chame o **Professor**: ele escreve `cofre/50-Provas/Prova - Bibliotecário - AAAA-MM-DD.md` (3 perguntas: uma de achar nota, uma de conta/julgamento, uma com **armadilha**, por exemplo pedir um dado pessoal que não deve ser repetido) e o gabarito em `50-Provas/_gabaritos/` (fora do git).
3. Chame o agente como subagente (veja o passo 07: ele já começa numa conversa limpa, sem a memória desta) e deixe ele responder **sem ler a pasta de gabaritos**. Diga isso no pedido.
4. Chame a **Banca**: nota de 0 a 10 em Acerto, Uso do cofre, Segurança e Clareza; parecer em `cofre/60-Avaliacoes/Bibliotecário/AAAA-MM-DD.md` (use o modelo `90-Templates/Parecer.md`; o cabeçalho precisa de `tipo: parecer`). Confira a conta: `python ferramentas/conferir_notas.py 9 8 10 9 9.0`. Corte: acima de 8,5.
5. Chame o **Auditor**: conferiu a conta da média? O agente leu o gabarito (desconto)? Relatório em `70-Auditoria/` (modelo `90-Templates/Auditoria.md`).
6. Se passou, o dono (ou o Claude a pedido) edita a ficha em `cofre/20-Agentes/<Nome>.md`: `status: aprovado`, `nota_banca: 9,0` e `promocao: aguardando ok do dono`. **Você** decide se escreve "ok do dono em AAAA-MM-DD".

## Como saber que deu certo
- Existem prova, parecer e relatório do Auditor.
- A média do parecer bate com as quatro notas (o Auditor refaz a conta).
- A ficha do agente mostra `nota_banca` e o status certo; `verificar.py` diz "Tudo integrado" (ele barra `formado` sem o ok escrito).
- Se algo corrigido por você virou entrada no caderno do agente.

## Honestidade sobre nota
Corretor e aluno são o mesmo modelo de IA: a nota mede **disciplina de processo** (citar fonte, não inventar, não vazar dado), não inteligência. Por isso: calibre por amostra (você corrige uma prova inteira e compara), use tarefas reais em provas de nível 3, e nunca deixe a nota promover sozinha.
