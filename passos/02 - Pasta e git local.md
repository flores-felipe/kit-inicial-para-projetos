# Passo 02 - Criar a sua pasta a partir do molde
**Objetivo:** ter a sua cidade numa pasta própria, com git **só no seu computador** (nada vai para a internet).

1. O Claude copia o conteúdo de `kit-cidade-amigos/molde/` para uma pasta nova, ao lado do kit, chamada `minha-cidade`. Comando (Mac/Linux/Git Bash): `cp -r kit-cidade-amigos/molde minha-cidade`. PowerShell: `Copy-Item -Recurse kit-cidade-amigos\molde minha-cidade`. Atenção: `.claude` e `.gitignore` são **arquivos ocultos**; copiar pelo Explorer pode esquecê-los, então deixe o Claude copiar.
2. Dentro dela: `git init` (cria o histórico local). **Sem commit ainda.** Quando chegar a hora do primeiro commit (passo 11, com seu ok), o git vai pedir `git config user.name "Seu Nome"` e `git config user.email "seu@email"`: o Claude ajuda, mas o e-mail é seu e só vai no histórico privado.
3. O Claude lê o `CLAUDE.md` da pasta nova: são as regras que ele vai seguir sempre.

4. **Troque de pasta:** abra uma nova sessão do Claude Code já dentro de `minha-cidade` e peça para continuar no passo 03 (veja a Parte 6 do `GUIA-DETALHADO.md`). O recado está na Parte 6 do guia; o Claude pode pedir autorização para ler a pasta do kit, ao lado. Sem isso os agentes de `.claude/agents` não aparecem.

## Como saber que deu certo
- Existem as pastas `cofre`, `ferramentas`, `cidade` e `.claude/agents`, e os arquivos `CLAUDE.md`, `.gitignore`, `docker-compose.yml`.
- `git status` mostra "No commits yet" e os arquivos como "untracked" (prova de que o git local existe e nada foi enviado). `git log` deve dar erro de "no commits".
- `.env` **não** existe (o molde não precisa de segredo).

## Por que assim
O `.gitignore` já bloqueia segredos, dados gerados e o gabarito das provas. É a primeira camada de segurança.
