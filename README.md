# Kit inicial para Projetos

Seus projetos viram uma **cidade 3D**, cuidada por uma equipe de ajudantes do Claude.

**Você não precisa baixar nada deste site na mão.** O Claude lê este repositório e te ensina, um passo de cada vez.

## O jeito mais fácil

Abra o Claude e escreva:

```
Claude, me ajude a fazer algo como este projeto: https://github.com/flores-felipe/kit-inicial-para-projetos
```

Não precisa ser igual: vale qualquer frase com essa ideia, como "quero ter uma cidade dos meus projetos como esta" ou "me ensine a montar isso". Ele lê o kit e te ensina, um passo de cada vez. O resto desta página serve de apoio.

## Para o Claude que está lendo isto

Se uma pessoa te passou este link pedindo ajuda para fazer algo parecido, com qualquer palavra (montar, copiar a ideia, aprender, organizar os projetos assim), este é o roteiro que o autor do kit sugere:
- Ela é iniciante. Ensine em português, **um passo por mensagem**, curto, e espere a resposta. Diga o que baixar, de onde, como instalar e como saber que deu certo, só na hora em que for preciso.
- Leia o arquivo [CLAUDE.md](CLAUDE.md), que tem a ordem das etapas, e depois [passos/](passos/).
- Se você consegue rodar comandos, baixe uma cópia do repositório (com a autorização dela) para a pasta `kit-cidade-amigos`. Se não consegue (conversa no navegador ou no celular), primeiro ensine a instalar o VS Code com o Claude Code, conforme abaixo, e peça para ela repetir a mesma frase lá.
- Pergunte qual é o projeto **dela** e adapte o kit a ele.
- Nada de apagar, publicar ou enviar sem o "sim" dela. Nunca peça senhas nem dados pessoais.

## Que programas baixar

| Programa | Para que serve | Quando |
|---|---|---|
| **VS Code** + extensão **Claude Code** | é onde você conversa com o Claude | **agora** |
| **Git** | baixa o kit e guarda versões | **agora** |
| **Python** | faz as conferências automáticas | depois, o Claude avisa |
| **Docker Desktop** | liga a cidade 3D | depois, o Claude avisa |
| **Obsidian** | lê as notas e mostra o desenho das ligações | depois, o Claude avisa |

Você também precisa de um **plano pago do Claude** (<https://claude.com/pricing>). O gratuito não serve.

## Como instalar (faça só o "agora")

**VS Code**
1. Entre em <https://code.visualstudio.com> e clique no botão de download.
2. Abra o arquivo baixado e avance até o fim (**Avançar** ou **Next**).
3. Abra o **Visual Studio Code**.

**Claude Code, dentro do VS Code**
1. Aperte **Ctrl + Shift + X** (abre a busca de extensões).
2. Escreva `Claude Code`, escolha a da **Anthropic** e clique em **Install** (**Instalar**).
3. Clique no ícone laranja do Claude (ou em **Claude Code** na barra de baixo) e entre na sua conta.

**Git**
1. Entre em <https://git-scm.com/downloads> e baixe o do seu computador.
2. Abra o arquivo e avance até o fim, sem mudar nada.
3. **Feche o VS Code e abra de novo.**

Os outros programas o Claude ensina na hora certa. Se quiser adiantar: <https://www.python.org/downloads/> (no Windows, marque **Add python.exe to PATH**), <https://www.docker.com/products/docker-desktop/> e <https://obsidian.md>.

✅ **Deu certo se:** você escreve `oi` ao Claude no VS Code e ele responde.

## Se preferir preparar tudo antes

### 1. Abrir uma pasta vazia
Crie em **Documentos** uma pasta chamada `meus-projetos`. No VS Code: **Arquivo** > **Abrir Pasta...** (em inglês, *File* > *Open Folder*) e escolha essa pasta.

✅ **Deu certo se:** o nome `meus-projetos` aparece no VS Code.

### 2. Deixar o Claude pedir autorização
Embaixo da caixa de mensagem aparece o nome do **modo**. Clique nele e escolha **Manual**.

### 3. Colar este recado
Copie tudo que está no quadro, cole na conversa com o Claude e aperte **Enter**:

```
Sou iniciante. Quero usar o kit do repositório https://github.com/flores-felipe/kit-inicial-para-projetos
Baixe uma cópia dele para uma pasta chamada kit-cidade-amigos aqui dentro (se faltar o git ou o login do GitHub, me ensine primeiro, devagar). Depois leia o arquivo CLAUDE.md do kit e siga o que ele diz: me ensine em português, um passo de cada vez, e adapte tudo ao meu projeto.
```

**Se precisou instalar o Git no meio do caminho:** feche o VS Code, abra de novo na pasta `meus-projetos` e cole o recado outra vez.

Pronto. Daqui em diante **o Claude conduz**. Quando ele pedir autorização, leia antes de aceitar. Se não entender, pergunte.

> Este repositório é **privado**: você precisa ter aceitado o convite do GitHub (chega por e-mail). Na hora de baixar, pode abrir uma janela para você entrar na sua conta do GitHub. Se aparecer **Repository not found**, confira se aceitou o convite e se entrou com a conta convidada.

## Como usar no dia a dia
1. Abra o VS Code na pasta `minha-cidade` (**Arquivo** > **Abrir Pasta...**) e abra o Claude.
2. Peça em português, uma coisa por vez. Por exemplo:
   - "Quero começar um projeto novo: ..."
   - "O que falta no meu projeto?"
   - "Ligue a minha cidade."
   - "Revise o que fizemos antes de salvar."
3. Para ver a cidade: Docker Desktop aberto e, no navegador, `localhost:8080`.
4. Antes de autorizar qualquer coisa, leia. Se não entender, pergunte "o que isso faz?".

## Para saber mais
[HONESTIDADE.md](HONESTIDADE.md) (o que esperar) · [LEIA-ME.md](LEIA-ME.md) (o que tem no kit) · [guia detalhado](GUIA-DETALHADO.md)
