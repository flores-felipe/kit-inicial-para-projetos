# Kit "Cidade dos Projetos" (versão genérica)

Um jeito de trabalhar com o Claude em que **seus projetos viram uma cidade 3D** e **um time de agentes especialistas** cuida da qualidade, da segurança e do aprendizado, tudo registrado em notas que você mesmo lê.

Este kit tem só **a forma de trabalhar**: nada de projeto, dado ou conta de ninguém.

## O que você vai ter no fim
- **Cofre de notas** (Obsidian): uma nota por projeto, por agente, por decisão, por regra. É a memória do time.
- **Cidade 3D** no navegador: cada projeto é um prédio, cada agente é um morador, o **JARVIS** é a pirâmide no centro. Atualiza sozinha quando você muda uma nota.
- **JARVIS e sinais:** todo trabalho de agente vira uma linha no "sinal do dia" (VERDE, AMARELO, VERMELHO). O JARVIS lê os sinais e cobra o que faltou.
- **Agentes de infraestrutura:** Guardião de segurança, Revisor de Código, Testador, Testador Visual, Jurista (direitos autorais e LGPD), Bibliotecário, Cartógrafo, Economista de tokens.
- **Evolução dos agentes:** Professor (provas e estudo), Banca (corrige com rubrica), Auditor (confere o processo). Só **você** promove um agente.
- **Jornal e rotina diária:** estudo diário dos agentes e "operários" (scripts) que conferem tudo sozinhos.
- **Ferramentas de conferência:** `verificar.py` (cofre), `conferir_notas.py` (conta da Banca), `varredura_segredos.py` (segredos e dados pessoais), `sinais.py`, `jornal.py`, `consumo.py`, `rotina.py`.

## O que tem na pasta
| Arquivo | Para quê |
|---|---|
| `PROMPT-MESTRE.md` | O texto que você cola no Claude Code para ele te guiar |
| `HONESTIDADE.md` | O que dá para reproduzir sozinho, o que custa tempo/dinheiro, o que não sai igual |
| `passos/01 ... 11` | O passo a passo, em etapas pequenas, cada uma com "como saber que deu certo" |
| `molde/` | A pasta pronta para copiar (cofre, agentes, ferramentas, cidade 3D) |
| `COMO-CHEGAMOS-NESSE-MODELO.md` | A história e as decisões por trás do jeito de trabalhar |

## Dica de sistema
No Mac/Linux troque `python` por `python3` nos comandos. Rode tudo de dentro da pasta `minha-cidade`.

## Começo rápido
1. Leia o `HONESTIDADE.md` (5 minutos).
2. Instale o que o passo 01 pede.
3. Abra o Claude Code nesta pasta e cole o `PROMPT-MESTRE.md`.

## Licença e marcas
Use e adapte à vontade para estudo e uso pessoal (licença MIT do kit: veja `LICENSE`). Nomes como Claude, Claude Code, Obsidian, Docker, GitHub e Three.js pertencem aos seus donos; este kit não é afiliado a eles. "JARVIS" é só o nome do hub: se um dia você publicar o seu, renomeie (ex.: "Central") ou peça ao Jurista para conferir.

## Créditos e licenças
Este molde não inclui arquivos de terceiros (a cidade usa formas simples). A biblioteca Three.js (MIT) é baixada pelo `npm` dentro do contêiner; se um dia publicar a cidade, mantenha o aviso de licença do Three.js. Pacotes de modelos 3D opcionais do autor Kenney (CC0) estão explicados no passo 08 e em `molde/cofre/30-Conhecimento/Licenças e créditos.md`.
