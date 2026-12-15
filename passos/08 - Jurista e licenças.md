# Passo 08 - O Jurista: direitos autorais e dados
**Objetivo:** nada ficar público com nome, marca, imagem, modelo ou dado que você não tem o direito de usar.

O Jurista **não substitui advogado**. Ele aponta riscos, confere licenças, escreve avisos de privacidade e diz quando consultar um profissional.

## Exercício
1. Peça ao Claude: "chame o Jurista e confira o nome do meu projeto: tem marca registrada ou nome parecido de empresa conhecida?" (Ele procura em fontes abertas e responde com cautela.)
2. Abra `cofre/30-Conhecimento/Licenças e créditos.md`. Toda coisa de terceiros que você usar entra na tabela: origem, licença, onde está o arquivo da licença, crédito.
3. **Opcional:** modelos 3D prontos. O autor Kenney (kenney.nl) publica pacotes **CC0**. Regras: o Jurista confere a licença na página do pacote no dia; o Claude diz **nome, origem e tamanho** e você dá o ok; guarda o `License.txt` junto; dá o crédito no README. Se o site bloquear o download automático, baixe pelo navegador (não force o bloqueio).

## Regras de dados (LGPD)
- Nenhum dado pessoal de ninguém (nome, documento, desempenho, valores pagos) entra no cofre ou no git sem decisão escrita sua.
- Dado de usuário de um app: só com aviso de privacidade e consentimento, escritos com o Jurista.
- Conteúdo de terceiros (apostilas, cursos, textos de sites): só para uso privado, fora do git.

## Como saber que deu certo
- Existe um parecer do Jurista no sinal do dia (`[Agente: Jurista de Direitos Autorais e LGPD]`).
- A tabela de licenças está preenchida (ou diz "nada de terceiros").
- `varredura_segredos.py` não acusa e-mails, CPF ou telefones.
