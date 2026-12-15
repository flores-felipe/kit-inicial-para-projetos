# Guia detalhado, clique por clique

> Só use se preferir fazer à mão. O caminho fácil está no [README.md](README.md): o Claude te guia.

Seus projetos viram uma **cidade 3D**, cuidada por uma equipe de ajudantes do Claude.

Este guia é para quem **nunca fez isso**. Faça **um passo de cada vez**, na ordem. Só passe adiante quando aparecer o **✅ Deu certo se**. Se travar, veja o fim da página.

**Antes de começar:**
- Você precisa de um **plano pago do Claude** (o gratuito não serve). Veja os preços em <https://claude.com/pricing>.
- Reserve algumas horas. Pode parar e continuar outro dia.
- Este guia foi escrito para **Windows**. No Mac a ideia é a mesma, mudam alguns nomes.
- Os programas e sites mudam com o tempo. Se um botão estiver diferente, não adivinhe: tire uma foto da tela e peça ajuda.

Você vai usar o **VS Code** (um programa grátis onde o Claude aparece dentro de um painel).

---

## Parte 1 · Instalar o VS Code e o Claude

### 1.1 Instalar o VS Code
1. Abra o navegador e entre em <https://code.visualstudio.com>.
2. Clique no botão grande de **download** para Windows.
3. Quando terminar de baixar, abra o arquivo baixado.
4. Aceite os termos e clique em **Avançar** (ou **Next**) até o fim.
5. Abra o programa **Visual Studio Code** (menu Iniciar do Windows).

✅ **Deu certo se:** o VS Code abre numa janela.

### 1.2 Deixar o VS Code em português
1. No teclado, aperte **Ctrl**, **Shift** e **X** juntos. Abre, à esquerda, uma busca de **extensões** (complementos).
2. Na caixa de busca, escreva `Portuguese Brazil`.
3. No resultado **Portuguese (Brazil) Language Pack**, clique em **Install**.
4. Se aparecer um aviso no canto pedindo para reiniciar, aceite.

✅ **Deu certo se:** os menus no alto passam a mostrar **Arquivo**, **Editar**...

### 1.3 Instalar o Claude dentro do VS Code
1. Aperte **Ctrl + Shift + X** de novo.
2. Na busca, escreva `Claude Code`.
3. Escolha a que se chama **Claude Code**, da **Anthropic** (confira o nome de quem publicou).
4. Clique em **Instalar**.

✅ **Deu certo se:** aparece um ícone **laranja em forma de estrela** na barra da esquerda, ou o texto **Claude Code** na barra bem de baixo da janela. Se não aparecer, feche o VS Code e abra de novo.

### 1.4 Entrar na sua conta
1. Clique no texto **Claude Code** na barra de baixo (ou no ícone laranja).
2. Se pedir para entrar, escolha a opção com a **assinatura do Claude.ai** (*Claude.ai subscription*).
3. O navegador abre. Entre na sua conta e autorize.
4. Volte ao VS Code.

✅ **Deu certo se:** aparece uma **caixa para escrever mensagem** para o Claude. Escreva `oi` e aperte **Enter**: ele responde.

---

## Parte 2 · Instalar as outras ferramentas

Uma por vez. Baixe, abra o arquivo e aceite as opções que já vêm marcadas.

| Programa | Para quê | Onde baixar | Atenção |
|---|---|---|---|
| **Git** | guardar versões | <https://git-scm.com/downloads> | pode avançar até o fim |
| **Python** | fazer as conferências | <https://www.python.org/downloads/> | **na primeira tela, marque "Add python.exe to PATH"** |
| **Docker Desktop** | ligar a cidade | <https://www.docker.com/products/docker-desktop/> | pode pedir para reiniciar o computador |
| **Obsidian** | ler as notas | <https://obsidian.md> | grátis |

Depois de tudo:
1. Abra o **Docker Desktop** e espere aparecer **Engine running** (motor ligado).
2. **Feche o VS Code e abra de novo.**

✅ **Deu certo se:** o Docker mostra *Engine running* e o Obsidian abre. O Git e o Python o Claude confere para você na Parte 5.

---

## Parte 3 · Baixar este kit

> **Plano B:** as Partes 3 a 5 são só para quando o recado do [README](README.md) não funcionar. Se o Claude já baixou o kit, pule para a Parte 6.

1. Abra <https://github.com/flores-felipe/kit-inicial-para-projetos>, clique no botão verde **Code** e depois em **Download ZIP**. (Se alguém já te mandou o .zip, pule este item.)
2. Na pasta **Downloads**, clique no .zip com o **botão direito** e escolha **Extrair Tudo**. Clique em **Extrair**.
3. Abra a pasta **Documentos**. Clique com o botão direito num espaço vazio, **Novo**, **Pasta**. Dê o nome `meus-projetos`.
4. Volte à pasta extraída. Entre nela até **ver o arquivo `PROMPT-MESTRE`**. Essa é a pasta certa.
5. Volte um nível, para ver essa pasta por fora. **Recorte** (botão direito) e **cole** dentro de `meus-projetos`.
6. Clique nela com o botão direito, **Renomear**, e escreva `kit-cidade-amigos`.

✅ **Deu certo se:** dentro de `Documentos` > `meus-projetos` > `kit-cidade-amigos` você vê o arquivo `PROMPT-MESTRE`.

---

## Parte 4 · Abrir a sua pasta no VS Code

1. No VS Code, clique no menu **Arquivo**.
2. Clique em **Abrir Pasta...**
3. Escolha `Documentos` > `meus-projetos` e clique em **Selecionar Pasta**.
4. Se perguntar se você **confia nos autores**, responda que **sim** (a pasta é sua).

✅ **Deu certo se:** à esquerda aparece `MEUS-PROJETOS` e, dentro, `kit-cidade-amigos`.

### 4.1 Pedir que o Claude sempre pergunte antes
1. Abra o Claude (clique em **Claude Code** na barra de baixo).
2. Logo abaixo da caixa de mensagem há o nome do **modo** (pode estar *Auto*).
3. Clique nele e escolha **Manual**.

✅ **Deu certo se:** embaixo da caixa aparece **Manual**. Assim ele **pede sua autorização** antes de mudar arquivos ou rodar comandos.

---

## Parte 5 · Dar o primeiro recado

1. À esquerda no VS Code, abra a pasta `kit-cidade-amigos` e clique em **PROMPT-MESTRE.md**.
2. Ache o texto que fica **entre as duas linhas com três crases** (```` ``` ````). É o primeiro bloco.
3. Selecione só esse texto com o mouse e aperte **Ctrl + C** (copiar).
4. Clique na caixa de mensagem do Claude e aperte **Ctrl + V** (colar).
5. Aperte **Enter**.
6. Responda às perguntas dele, **uma de cada vez**.

Quando ele pedir autorização, **leia antes de aceitar**. Se não entender, pergunte: "o que isso faz, em palavras simples?". Se for apagar, baixar ou enviar algo que você não esperava, **recuse**.

✅ **Deu certo se:** ele responde explicando o que vão construir e pergunta qual é o seu projeto.

---

## Parte 6 · Trocar de pasta (importante, não pule)

Depois do **passo 02** que o Claude vai fazer com você, existirá a pasta `meus-projetos\minha-cidade`. Os ajudantes só funcionam se o VS Code estiver aberto **nela**.

1. **Arquivo** > **Abrir Pasta...**
2. Escolha `meus-projetos` > `minha-cidade`.
3. Abra o Claude de novo (barra de baixo) e confira o modo **Manual**.
4. Copie o recado que o Claude preparou na conversa anterior (ele leva o nome e o objetivo do seu projeto). Se ele não preparou, copie este, complete o que está entre `< >` e envie:

```
Continue o kit a partir do passo 03. O kit está na pasta ../kit-cidade-amigos (leia CLAUDE.md, LEIA-ME.md, PROMPT-MESTRE.md e passos/). Siga as mesmas regras do prompt mestre. Meu projeto é <nome>, serve para <objetivo> e o primeiro resultado que quero ver é <resultado>.
```

✅ **Deu certo se:** o Claude responde dizendo que está no passo 03.

---

## Parte 7 · Ver a sua cidade

1. No passo 05 o Claude liga a cidade (o Docker Desktop precisa estar aberto).
2. Abra o navegador e digite na barra de endereço: `localhost:8080`

✅ **Deu certo se:** aparece uma pirâmide num lago e um prédio para o seu projeto.

---

## Se algo der errado

| O que aconteceu | O que fazer |
|---|---|
| Não acho o Claude no VS Code | aperte **Ctrl + Shift + P**, escreva `Claude` e escolha a opção que abre o Claude numa nova aba |
| Erro com "docker" ou "pipe" | abra o Docker Desktop, espere *Engine running*, tente de novo |
| Docker pede "WSL" ou "virtualização" | copie a mensagem e peça ajuda ao Claude. A cidade pode ficar para depois |
| "python não é reconhecido" | instale o Python de novo, marcando **Add python.exe to PATH** |
| A porta 8080 está ocupada | diga ao Claude: "use outra porta" |
| Acabou o limite do plano | espere reiniciar (o Claude avisa quando) e continue |
| Outra coisa | tire uma foto da tela ou copie o erro e cole no Claude: "me explique e resolva" |

**Nunca** escreva senhas, chaves ou dados pessoais na conversa.

**Prefere o aplicativo Claude para computador em vez do VS Code?** Também funciona: nele há uma área chamada **Code**, onde se escolhe a pasta. A posição dos botões muda conforme a versão, por isso este guia usa o VS Code.

## Para saber mais
[LEIA-ME.md](LEIA-ME.md) (o que tem no kit) · [passos/](passos/) (as 11 etapas) · [HONESTIDADE.md](HONESTIDADE.md) · [COMO-CHEGAMOS-NESSE-MODELO.md](COMO-CHEGAMOS-NESSE-MODELO.md)
