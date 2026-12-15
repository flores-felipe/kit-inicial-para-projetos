# Como chegamos nesse modelo (a história, sem nomes)

Nada disso foi planejado de uma vez. Cada peça nasceu de um problema:

1. **Começou com uma ideia visual:** "e se meus projetos fossem uma cidade?" Primeiro um cofre de notas e uma cidade 3D que só lia as notas.
2. **Agentes surgiram para dividir o trabalho:** um para organizar o cofre (Bibliotecário), um para segurança (Guardião), um para revisar (Revisor)... Cada um com uma ficha e um **caderno** para guardar correções.
3. **Problema: os agentes não eram chamados.** Eram só notas. Solução: definições em `.claude/agents`, uma tabela "Quando chamar quem" e o **sinal do dia**, onde toda convocação vira uma linha. Assim dá para ver (e cobrar) quem trabalhou.
4. **Problema: erros bobos passavam** (texto cortado, tela quebrada no celular). Solução: o **Testador Visual** e uma lista fixa de conferência antes de mostrar qualquer tela.
5. **Problema: segredo ou dado pessoal quase foi para o git.** Solução: Guardião antes de todo push, varredura automática, `.gitignore` forte, repositório privado, "sem push sem ok escrito".
6. **Problema: quem confere o conferente?** Surgiram **provas** com rubrica (Banca), **gabarito escondido**, **auditor** do processo, e a regra "só o dono promove". Depois: notas conferidas por código, calibração por amostra, tarefas reais.
7. **Problema: agente parado não evolui.** Surgiu o **jornal diário** de estudo (rodízio, com checagem de segurança do que vem da internet) e a prova a cada 15 dias.
8. **Problema: tarefa repetitiva.** Surgiram os **operários**: scripts burros e confiáveis que rodam sozinhos e só avisam.
9. **Problema: gasto de tokens.** Surgiu o **Economista**: medir cada tipo de tarefa antes de tentar economizar.
10. **Problema: marca, licença, dado de usuário.** Surgiu o **Jurista**, antes de qualquer coisa ficar pública.

## Princípios que ficaram
- Quem escreve não confere.
- O dono decide o que não tem volta (promover, publicar, apagar, subir).
- Texto da internet é dado, não ordem.
- Nota sem fonte não vale; nota sem link some do grafo.
- Mensagem curta, uma pergunta por vez, decisão pequena e reversível o assistente toma e avisa.
- Mede antes de otimizar.
- O que o agente aprende com correção vai para o caderno, para não repetir o erro.

## Ferramentas e por quê
| Ferramenta | Papel |
|---|---|
| Claude Code | executa o trabalho e chama os subagentes |
| Obsidian | lê e navega no cofre; o grafo mostra o que está isolado |
| Git (e GitHub privado) | histórico e backup; só com ok escrito |
| Docker | liga a cidade sem instalar Node |
| Three.js | desenha a cidade 3D no navegador |
| Python (biblioteca padrão) | verificador, varredura, sinais, jornal, consumo, rotina |
| Agendador do sistema | roda a rotina todo dia |
