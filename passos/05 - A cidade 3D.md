# Passo 05 - Ligar a cidade 3D
**Objetivo:** ver os projetos como prédios, em tempo real.

1. Abra o Docker Desktop (espere "Engine running").
2. Na pasta `minha-cidade`: `docker compose up -d --build` (a primeira vez demora alguns minutos).
3. Abra no navegador: <http://localhost:8080>.
4. Teste ao vivo: mude o `status` do seu projeto no Obsidian (de `ativo` para `pausado`) e veja a cor do prédio mudar em até 3 segundos. Clique num prédio ou num morador para ver a ficha.

## Como saber que deu certo
- No PowerShell, nos comandos abaixo use `curl.exe` no lugar de `curl`.
- Pelo terminal: `curl http://127.0.0.1:8080/api/estado` devolve um texto JSON com o nome do seu projeto em `projetos`.
- Aparece uma pirâmide azul (SI Brain) no lago, bolinhas em volta (agentes) e um prédio por projeto.
- O topo mostra "N projeto(s) · N agente(s) · sinais de hoje".
- `docker compose ps` mostra o serviço rodando. Para desligar: `docker compose down`.

## Se a porta 8080 já estiver em uso
Escolha outra porta (ex.: 8090) e um nome de conjunto, para não misturar com nada que já rode. Use o mesmo bloco para ligar, ver e desligar. Depois abra a porta nova no navegador.

**Windows (PowerShell):**
```
$env:CIDADE_PORTA=8090
docker compose -p minha-cidade-2 up -d --build
docker compose -p minha-cidade-2 ps
docker compose -p minha-cidade-2 down
```
**Mac, Linux ou Git Bash:**
```
CIDADE_PORTA=8090 docker compose -p minha-cidade-2 up -d --build
CIDADE_PORTA=8090 docker compose -p minha-cidade-2 ps
CIDADE_PORTA=8090 docker compose -p minha-cidade-2 down
```
(O último comando de cada bloco **desliga** a cidade: só rode quando quiser desligar.)

## Sem Docker (alternativa)
No PowerShell, se `npm install` disser que `npm.ps1` não pode ser carregado, use `npm.cmd install` (não mude a política de execução).
Com Node 20+ instalado: `cd cidade`, `npm install`, e rode `node servidor.mjs` (no PowerShell: `$env:COFRE_DIR="..\cofre"; node servidor.mjs`). Abre em <http://localhost:8080>, só neste computador.

## Como a cidade funciona (para você poder pedir mudanças)
`cidade/servidor.mjs` lê o cofre (somente leitura) e entrega `/api/estado`; `cidade/public/cidade.js` desenha com Three.js. Cor do prédio = `status`; altura = `etapa`; morador = agente; cor do morador = status do agente.

## Segurança
A porta abre só em `127.0.0.1` (só o seu computador); o cofre entra como `:ro` (somente leitura); texto das notas nunca vira HTML.

## Quer deixar mais bonito?
Aprenda a pedir, **uma melhoria por vez**: água, luz, ruas, árvores, ilhas por projeto. A cada uma, o Testador Visual tira capturas no computador e no celular antes de você ver.
