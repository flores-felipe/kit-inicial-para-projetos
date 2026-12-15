# Passo 04 - Trocar o exemplo pelo seu primeiro projeto
**Objetivo:** um projeto seu virar um prédio.

1. Diga ao Claude, em uma frase, qual é o seu projeto e para quem. (Pode ser pequeno: um app, um estudo, uma coleção.)
2. O Claude cria `cofre/10-Projetos/<Nome>.md` a partir de `90-Templates/Projeto.md` (campos: `status`, `codigo`, `etapa`, `agente_ativo`) e cria, **dentro de `minha-cidade`**, a pasta de código com o nome do campo `codigo`.
3. Ele renomeia ou remove o "Projeto Exemplo" (**pergunte antes de apagar**). O cofre não depende mais dele (o SI Brain não aponta para o exemplo).
4. `python ferramentas/verificar.py`.

## Como saber que deu certo
- `verificar.py` diz "Tudo integrado".
- A nota aparece no grafo do Obsidian, ligada ao SI Brain.
- (Depois do passo 05) o projeto vira um prédio na cidade.

## Dica
Projeto grande? Comece com o menor resultado visível. A **etapa** (`1/4`, `2/4`...) é a altura do prédio na cidade.
