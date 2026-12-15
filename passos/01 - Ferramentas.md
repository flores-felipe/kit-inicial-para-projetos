# Passo 01 - Instalar as ferramentas
**Objetivo:** ter no computador tudo o que o resto precisa. **Tempo:** 30 a 60 min.

| Ferramenta | Para quê | Obrigatória? |
|---|---|---|
| **Claude Code** (no VS Code, como no README; o app de computador também serve) com plano pago | quem trabalha por você | sim |
| **Git** | guardar versões do trabalho | sim |
| **Python 3.10+** | as ferramentas de conferência | sim |
| **Obsidian** (grátis) | ler e navegar nas notas, ver o grafo | recomendado |
| **Docker Desktop** (grátis para uso pessoal e pequenas empresas; confira os termos atuais) | ligar a cidade 3D sem instalar Node | recomendado |
| **Conta no GitHub** | backup privado | só no passo 11, opcional |

Quem faz: **você** instala (o Claude não deve instalar programas sem você ver). Peça ao Claude os links atuais e o passo a passo para o seu sistema.

## Como saber que deu certo
O Claude roda e mostra (todas devem dar um número de versão):
```
git --version
python --version      (no Mac/Linux pode ser: python3 --version)
docker --version
```
Obsidian: abre e mostra a tela inicial. Claude Code: responde a uma mensagem sua.

## Se não deu certo
- `docker` "pipe" ou "daemon not running": abra o Docker Desktop e espere "Engine running".
- `python` não encontrado no Windows: reinstale marcando "Add Python to PATH".
