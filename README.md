# Kit inicial para Projetos

Seus projetos viram uma **cidade 3D**, cuidada por um time de agentes do Claude. Este guia é para quem **nunca fez isso**. Vá com calma: uma parte por vez. Se travar em qualquer ponto, copie a mensagem de erro e pergunte ao Claude.

**Antes de começar, saiba:**
- Precisa de um **plano pago do Claude** (Pro, Max ou outro pago). O gratuito não serve. Preços: <https://claude.com/pricing>
- Reserve algumas horas. Pode parar e continuar outro dia.
- O resultado é uma versão **simples** da cidade. Leia o [HONESTIDADE.md](HONESTIDADE.md).

---

## Parte 1 · Instalar o Claude (10 min)
1. Abra <https://code.claude.com/docs/en/desktop-quickstart> (a página está em inglês).
2. Clique em **Download for Windows** (ou **Download for macOS**).
3. Abra o arquivo que baixou e siga o instalador.
4. Abra o programa **Claude** (no Windows: menu Iniciar) e entre com a sua conta.

✅ **Deu certo se:** o app abre e você vê, na barra lateral, a opção **Code**.

## Parte 2 · Instalar as outras ferramentas (30 a 60 min)
Instale uma por vez. Em cada uma, baixe, abra o instalador e aceite as opções já marcadas.

| Programa | Onde baixar | Atenção |
|---|---|---|
| **Git** (guarda versões) | <https://git-scm.com/downloads> | pode só clicar "Next" até o fim |
| **Python** (roda as conferências) | <https://www.python.org/downloads/> | no Windows, marque **Add python.exe to PATH** na primeira tela |
| **Docker Desktop** (liga a cidade) | <https://www.docker.com/products/docker-desktop/> | pode pedir para reiniciar o computador; depois abra e espere **Engine running** |
| **Obsidian** (lê as notas) | <https://obsidian.md> | grátis |

✅ **Deu certo se:** o Docker mostra "Engine running" e o Obsidian abre. Git e Python o Claude confere para você na Parte 5.

Depois de instalar, **feche e abra de novo** o app Claude.

## Parte 3 · Baixar este kit (5 min)
Este repositório é privado. Você precisa de um **convite** (aceite o e-mail do GitHub e entre na sua conta) ou de um **arquivo .zip** que a pessoa te mandou.

1. **Pelo GitHub:** nesta página, clique no botão verde **Code** e depois em **Download ZIP**. **Recebeu o .zip por mensagem:** salve-o em Downloads e siga.
2. Na pasta **Downloads**, clique com o botão direito no .zip e escolha **Extrair Tudo** (no Mac: dois cliques).
3. Na pasta **Documentos**, crie uma pasta chamada `meus-projetos`.
4. Arraste para dentro dela a pasta extraída, aquela em que você **vê o arquivo `PROMPT-MESTRE.md`**. (O Windows às vezes cria uma pasta dentro da outra: pegue a de dentro.)
5. **Renomeie** essa pasta para `kit-cidade-amigos` (botão direito, Renomear).

✅ **Deu certo se:** existe `Documentos\meus-projetos\kit-cidade-amigos\PROMPT-MESTRE.md`.

## Parte 4 · Abrir o Claude na sua pasta (2 min)
1. No app Claude, clique em **Code**.
2. Embaixo da caixa de mensagem, no primeiro botão, escolha **Local**.
3. No botão da pasta, ao lado, clique em **Open folder…** e escolha `meus-projetos`.
4. No botão do modo de permissão, escolha **Manual**. Assim o Claude **pede sua autorização** antes de mudar arquivos ou rodar comandos.

✅ **Deu certo se:** o nome `meus-projetos` aparece embaixo da caixa de mensagem.

## Parte 5 · Dar o primeiro recado ao Claude
1. Abra o arquivo [PROMPT-MESTRE.md](PROMPT-MESTRE.md) (no seu computador: botão direito, **Abrir com**, **Bloco de Notas**).
2. Copie **só o primeiro texto entre as linhas com três crases** (```` ``` ````). No GitHub ele aparece como um quadro cinza.
3. Cole na caixa de mensagem do Claude e aperte **Enter**.
4. Responda às perguntas dele, uma de cada vez.

Quando ele pedir autorização, **leia antes de aceitar**. Se não entender, pergunte: "o que isso faz, em palavras simples?". Se for apagar, baixar ou enviar algo que você não esperava, **recuse**.

## Parte 6 · Trocar de pasta (importante, não pule)
Depois do **passo 02**, o Claude terá criado a pasta `meus-projetos\minha-cidade`. Os agentes só funcionam se o Claude estiver aberto **nela**:
1. Comece uma **nova sessão** no Code.
2. Repita a Parte 4, mas escolhendo a pasta `minha-cidade`.
3. Cole este recado:

```
Continue o kit a partir do passo 03. O kit está na pasta ../kit-cidade-amigos (leia LEIA-ME.md, PROMPT-MESTRE.md e passos/). Siga as mesmas regras do prompt mestre.
```

✅ **Deu certo se:** o Claude responde dizendo que está no passo 03.

## Parte 7 · Ver a sua cidade
No passo 05 o Claude liga a cidade. Abra o navegador em <http://localhost:8080>.

✅ **Deu certo se:** aparece uma pirâmide num lago e um prédio para o seu projeto.

---

## Se algo der errado
| O que aparece | O que fazer |
|---|---|
| "docker: command not found" ou erro com "pipe" | abra o Docker Desktop, espere "Engine running", tente de novo |
| Docker pede "WSL" ou "virtualização" | copie a mensagem e peça ajuda ao Claude. A cidade pode ficar para depois: os outros passos funcionam sem ela |
| "python não é reconhecido" | reinstale o Python marcando **Add python.exe to PATH** |
| A porta 8080 está ocupada | diga ao Claude: "use outra porta" |
| Acabou o limite do plano | espere reiniciar (o app mostra quando) e continue |
| Qualquer outra coisa | copie o erro inteiro e cole no Claude: "me explique e resolva" |

**Nunca** cole senhas, chaves ou documentos pessoais na conversa.

## Para saber mais
[LEIA-ME.md](LEIA-ME.md) (o que tem no kit) · [passos/](passos/) (as 11 etapas) · [COMO-CHEGAMOS-NESSE-MODELO.md](COMO-CHEGAMOS-NESSE-MODELO.md)
