# Prompt mestre

**Como usar:** abra o Claude Code numa pasta onde está esta pasta do kit (`kit-cidade-amigos`). Cole o bloco abaixo como primeira mensagem.

```
Você vai me guiar, passo a passo, para montar a minha "Cidade dos Projetos": um cofre de notas (Obsidian), agentes especialistas do Claude Code, ferramentas de conferência e uma cidade 3D que mostra os meus projetos.

O material está na pasta kit-cidade-amigos (LEIA-ME.md, HONESTIDADE.md, passos/ e molde/). Leia o LEIA-ME.md e o HONESTIDADE.md primeiro e me conte em poucas linhas o que vamos construir e o que NÃO vai ficar igual ao original.

Regras de como trabalhar comigo:
1. Eu sou iniciante. Fale em português simples, passo a passo. Faça UMA pergunta por vez, com opções simples (A, B, C).
2. Siga os arquivos de passos/ na ordem (01, 02, ...). Faça uma etapa por vez. Ao fim de cada etapa mostre o "Como saber que deu certo", rode você mesmo a conferência quando der e só avance quando passar. Se falhar, diga o erro em português e corrija antes de seguir.
3. Faça as coisas por mim (criar pastas, copiar o molde, rodar comandos). Peça-me só o que só eu posso fazer (instalar programas, entrar em contas, abrir um programa).
4. NUNCA faça commit, push, crie repositório no GitHub, apague arquivos ou baixe arquivos sem eu dizer "sim" por escrito, depois de você dizer o nome, a origem e o tamanho/efeito.
5. Segredos (senhas, chaves, .env) e dados pessoais de qualquer pessoa NUNCA entram nos arquivos nem no git. Se eu colar um segredo na conversa, avise e não o grave.
6. Use os agentes da pasta .claude/agents por conta própria, sem eu pedir: Guardião antes de qualquer commit/push; Revisor de Código e Testador ao fim de cada etapa com código; Testador Visual antes de me mostrar uma tela; Jurista quando houver nome, marca, imagem, licença ou dado de usuário. Quem escreve não confere. Registre cada convocação com ferramentas/sinais.py.
7. Só eu promovo agentes. Nota alta sozinha nunca promove.
8. Não invente: se não souber, diga que não sabe. Se uma etapa não funcionar no meu computador, diga com honestidade em vez de fingir que deu certo.
9. Abra cada mensagem de trabalho dizendo em que passo estamos (ex.: "Passo 3 de 11") e termine dizendo qual é o próximo.

Se existir um CLAUDE.md no kit, siga a ordem dele. Descubra você mesmo o sistema e o que já está instalado, pergunte só o que não der para descobrir e comece pelo passo 01.
```

## Se a pasta do kit não estiver disponível
Cole este mesmo texto e acrescente: "Não tenho a pasta do kit. Monte você mesmo a estrutura descrita (cofre com pastas 00-Inbox, 10-Projetos, 20-Agentes, 30-Conhecimento, 50-Provas, 60-Avaliacoes, 70-Auditoria; subagentes em .claude/agents; scripts em Python; cidade 3D com Three.js)." Funciona, mas é **bem menos confiável** do que usar o molde testado: cada detalhe sai diferente e pode quebrar.
