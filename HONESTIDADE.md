# Honestidade: o que esperar

Resposta curta à pergunta "um amigo iniciante manda o Claude seguir e chega em algo parecido funcionando?":
**Chega ao esqueleto funcionando (cofre, agentes, sinais, cidade 3D, rotina). Não chega igual à versão original, e o que a torna valiosa (anos de hábito, notas, correções) só vem com o uso.**

## O que um iniciante consegue reproduzir sozinho (testado)
- O **cofre** de notas e as regras de organização, com um verificador automático.
- Os **11 agentes** como subagentes do Claude Code, com fichas e cadernos.
- Os **sinais** (VERDE/AMARELO/VERMELHO) e o SI Brain como convenção + scripts.
- A **varredura de segredos e dados pessoais** antes de subir qualquer coisa.
- A **cidade 3D simples** (formas geométricas, Three.js) lendo o cofre ao vivo, no Docker.
- O **ciclo de provas** (Professor, Banca, Auditor, rubrica), o **jornal** e a **rotina diária**, na versão básica.
- Tempo do esqueleto: pode levar de algumas horas a um fim de semana, se nada travar na instalação. (Testado em pasta vazia por um agente simulando iniciante; não foi testado em computador de amigo de verdade.)

## O que exige tempo, dinheiro ou computador
- **Plano pago do Claude Code.** Os agentes, as provas e o jornal gastam bastante: cada subagente é uma conversa extra. Confira os planos e preços atuais no site da Anthropic; use o `consumo.py` para medir. Em plano básico você pode bater no limite de 5 horas; combine tarefas grandes para depois do reinício do limite.
- **Docker Desktop** pede virtualização ligada na BIOS e, no Windows, WSL2; em computador antigo ou com pouca memória pode ser lento. Sem Docker é possível rodar com Node instalado (peça ao Claude para adaptar).
- **Tempo de verdade:** o visual bonito (água, luz, ilhas, ciclo do dia) vem de muitas rodadas de "melhora isso", cada uma com captura de tela conferida. Conte dias, não horas.
- **Atenção sua:** o método só funciona se **você** decide (promover agente, commit, publicar) e corrige os agentes. Sem isso vira uma pasta bonita parada.
- **Conteúdo de terceiros:** modelos 3D, imagens e textos precisam de licença conferida. Só o que for CC0/livre, com crédito.

## O que NÃO vai sair igual ao original
- **Visual:** o original é bem mais elaborado (cenário em ilhas, água, vegetação, prédios desenhados à mão, ciclo do dia, barcos e carros com modelos prontos). O molde é geométrico de propósito: funciona em qualquer máquina e não depende de arquivos de terceiros.
- **Quantidade e qualidade dos agentes:** o original tem dezenas de agentes, cada um com caderno cheio de correções acumuladas. O molde dá 11 com cadernos vazios. **A qualidade vem das correções que você fizer**, não do kit.
- **SI Brain:** aqui é convenção, sinais e scripts. Ele "cobra" porque o Claude lê os sinais e avisa; nenhum script faz essa cobrança sozinho (só `rotina.py` roda sozinho). Painel de perguntas ao cofre, vigias agendados por projeto e quadros de agentes na própria cidade são evoluções que você pode pedir depois.
- **Integrações:** conectores (planilhas, Drive), tarefas agendadas do Claude e coleta de dados de projetos específicos não fazem parte do kit.
- **Os resultados do Claude variam** de uma conversa para outra: o mesmo prompt pode produzir arquivos um pouco diferentes. O molde existe justamente para reduzir essa variação.

## Limites do método (vale saber antes de confiar)
- **Nota de agente não é prova de competência.** Quem corrige é o mesmo tipo de modelo de quem responde; a nota mede disciplina de processo (citar fonte, não inventar, não vazar dado). Calibre por amostra e use tarefas reais.
- **A varredura de segredos reduz o risco, não zera.** Leia também o diff antes de subir.
- **O Jurista não é advogado.** Ele aponta riscos; decisão de risco alto precisa de profissional.
- **Agentes erram.** Por isso existem revisão cruzada, sinais e o seu ok escrito nas decisões que não têm volta.
