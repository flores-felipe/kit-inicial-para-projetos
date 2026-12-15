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

function lerPasta(sub) {
  const dir = path.join(COFRE, sub);
  if (!fs.existsSync(dir)) return [];
  return fs.readdirSync(dir).filter((f) => f.endsWith(".md")).sort().map((f) => {
    const c = frontmatter(fs.readFileSync(path.join(dir, f), "utf-8"));
    return { nome: c.nome_na_cidade || f.replace(/\.md$/, ""), ...c };
  });
}

function estado() {
  const sinaisDir = path.join(COFRE, "00-Inbox", "Sinais");
  const d = new Date();
  const hoje = `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`; // data LOCAL, igual ao sinais.py
  let alertas = { VERDE: 0, AMARELO: 0, VERMELHO: 0 };
  if (fs.existsSync(sinaisDir)) {
    for (const f of fs.readdirSync(sinaisDir).filter((x) => x.startsWith(hoje))) {
      const t = fs.readFileSync(path.join(sinaisDir, f), "utf-8");
      for (const cor of Object.keys(alertas)) alertas[cor] += (t.match(new RegExp(`\\*\\*${cor}\\*\\*`, "g")) || []).length;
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
  } catch { return pedido400(res); } // URL malformada não derruba o servidor
  if (url.pathname === "/api/estado") {
    res.writeHead(200, { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store" });
    res.end(JSON.stringify(estado()));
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
