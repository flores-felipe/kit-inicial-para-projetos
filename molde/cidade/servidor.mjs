// Servidor da cidade: sem dependências além do three (servido ao navegador).
// Lê o cofre SÓ PARA LEITURA e entrega o estado em /api/estado.
import http from "node:http";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const AQUI = path.dirname(fileURLToPath(import.meta.url));
const COFRE = process.env.COFRE_DIR || path.join(AQUI, "..", "cofre");
const PORT = Number(process.env.PORT || 8080);
const HOST = process.env.HOST || "127.0.0.1"; // no Docker o compose passa 0.0.0.0 (e publica só em 127.0.0.1)
const TIPOS = { ".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8", ".mjs": "text/javascript; charset=utf-8", ".css": "text/css", ".json": "application/json", ".glb": "model/gltf-binary" };

function frontmatter(texto) {
  const m = texto.match(/^---\r?\n([\s\S]*?)\r?\n---/);
  const campos = {};
  if (!m) return campos;
  for (const linha of m[1].split(/\r?\n/)) {
    const i = linha.indexOf(":");
    if (i > 0 && !/^\s/.test(linha)) campos[linha.slice(0, i).trim()] = linha.slice(i + 1).trim().replace(/^["']|["']$/g, "");
  }
  return campos;
}

// Só arquivos .md (uma pasta chamada "x.md" não derruba o servidor)
function arquivos(dir) {
  return fs.readdirSync(dir, { withFileTypes: true }).filter((e) => e.isFile() && e.name.endsWith(".md")).map((e) => e.name).sort();
}
function ler(arquivo) {
  try { return fs.readFileSync(arquivo, "utf-8").replace(/^\uFEFF/, ""); } catch { return ""; }
}

function lerPasta(sub) {
  const dir = path.join(COFRE, sub);
  if (!fs.existsSync(dir)) return [];
  return arquivos(dir).map((f) => {
    const c = frontmatter(ler(path.join(dir, f)));
    return { nome: c.nome_na_cidade || f.replace(/\.md$/, ""), ...c };
  });
}

function estado() {
  const sinaisDir = path.join(COFRE, "00-Inbox", "Sinais");
  const d = new Date();
  const hoje = `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`; // data LOCAL, igual ao sinais.py
  let alertas = { VERDE: 0, AMARELO: 0, VERMELHO: 0 };
  if (fs.existsSync(sinaisDir)) {
    for (const f of arquivos(sinaisDir).filter((x) => x.startsWith(hoje))) {
      const t = ler(path.join(sinaisDir, f));
      for (const cor of Object.keys(alertas)) alertas[cor] += (t.match(new RegExp(`^- \\*\\*${cor}\\*\\*`, "gm")) || []).length;
    }
  }
  return {
    projetos: lerPasta("10-Projetos").filter((p) => p.tipo === "projeto"),
    agentes: lerPasta("20-Agentes").filter((a) => a.tipo === "agente"),
    alertas,
    hoje,
  };
}

function servir(res, arquivo) {
  fs.readFile(arquivo, (err, dados) => {
    if (err) { res.writeHead(404); res.end("Não encontrado"); return; }
    res.writeHead(200, { "Content-Type": TIPOS[path.extname(arquivo)] || "application/octet-stream" });
    res.end(dados);
  });
}

function seguro(base, pedido) {
  const alvo = path.normalize(path.join(base, pedido));
  return alvo.startsWith(base + path.sep) || alvo === base ? alvo : null; // barra "../"
}

function pedido400(res) { res.writeHead(400); res.end("Pedido inválido"); }

http.createServer((req, res) => {
  let url, caminho;
  try {
    url = new URL(req.url, "http://localhost");
    caminho = decodeURIComponent(url.pathname);
    if (caminho.includes("\0")) return pedido400(res); // byte nulo derrubaria o readFile
  } catch { return pedido400(res); } // URL malformada não derruba o servidor
  if (url.pathname === "/api/estado") {
    let corpo;
    try { corpo = JSON.stringify(estado()); } catch (e) { console.error(e); res.writeHead(500); res.end("Erro ao ler o cofre"); return; }
    res.writeHead(200, { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store" });
    res.end(corpo);
    return;
  }
  if (url.pathname.startsWith("/vendor/three/")) {
    const alvo = seguro(path.join(AQUI, "node_modules", "three"), caminho.slice("/vendor/three/".length));
    return alvo ? servir(res, alvo) : (res.writeHead(400), res.end("Pedido inválido"));
  }
  const pedido = caminho === "/" ? "index.html" : caminho.slice(1);
  const alvo = seguro(path.join(AQUI, "public"), pedido);
  alvo ? servir(res, alvo) : (res.writeHead(400), res.end("Pedido inválido"));
}).listen(PORT, HOST, () => console.log(`Cidade em http://localhost:${PORT} (cofre: ${COFRE})`));
