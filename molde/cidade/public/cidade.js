// A cidade: cada projeto é um prédio num anel; o SI Brain é a pirâmide no centro;
// cada agente é um morador (esfera) perto do centro. Só usa formas simples (sem modelos de terceiros).
import * as THREE from "three";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";

const COR_STATUS = { ativo: 0x2ecc71, ideia: 0xf1c40f, proposta: 0xf39c12, pausado: 0x95a5a6, concluido: 0x3498db, arquivado: 0x7f8c8d };
const COR_AGENTE = { matriculado: 0x95a5a6, estudando: 0xf1c40f, aprovado: 0x3498db, formado: 0x2ecc71, reprovado: 0xe74c3c };

const cena = new THREE.Scene();
cena.background = new THREE.Color(0x0b1b2b);
cena.fog = new THREE.Fog(0x0b1b2b, 80, 220);
const camera = new THREE.PerspectiveCamera(55, innerWidth / innerHeight, 0.1, 500);
camera.position.set(40, 35, 55);
if (camera.aspect < 1) { // celular em pé: afasta a câmera (e a neblina junto) para caber
  const f = Math.min(1.8, 1 / camera.aspect);
  camera.position.multiplyScalar(f); cena.fog.near *= f; cena.fog.far *= f;
}
const render = new THREE.WebGLRenderer({ antialias: true });
render.setSize(innerWidth, innerHeight);
render.setPixelRatio(Math.min(devicePixelRatio, 2));
document.body.appendChild(render.domElement);
const controles = new OrbitControls(camera, render.domElement);
controles.maxPolarAngle = Math.PI / 2.1;
controles.target.set(0, 4, 0);

cena.add(new THREE.HemisphereLight(0xcfe8ff, 0x1a2a1a, 1.1));
const sol = new THREE.DirectionalLight(0xffffff, 1.4);
sol.position.set(40, 60, 20);
cena.add(sol);

const chao = new THREE.Mesh(new THREE.CircleGeometry(70, 64), new THREE.MeshStandardMaterial({ color: 0x2f5d3a }));
chao.rotation.x = -Math.PI / 2;
cena.add(chao);
const lago = new THREE.Mesh(new THREE.CircleGeometry(14, 48), new THREE.MeshStandardMaterial({ color: 0x1d6fa5, roughness: 0.2 }));
lago.rotation.x = -Math.PI / 2;
lago.position.y = 0.05;
cena.add(lago);

// SI Brain: pirâmide de vidro no meio do lago
const hub = new THREE.Mesh(new THREE.ConeGeometry(5, 9, 4), new THREE.MeshStandardMaterial({ color: 0x7fd4ff, transparent: true, opacity: 0.75 }));
hub.position.y = 4.5;
hub.rotation.y = Math.PI / 4;
hub.userData = { titulo: "SI Brain", texto: "O hub da cidade: lê os sinais de todos os projetos e supervisiona os agentes." };
cena.add(hub);

function etiqueta(texto) {
  const c = document.createElement("canvas");
  c.width = 512; c.height = 96;
  const g = c.getContext("2d");
  g.fillStyle = "rgba(0,0,0,.55)"; g.fillRect(0, 0, 512, 96);
  g.fillStyle = "#fff"; g.font = "bold 40px system-ui"; g.textAlign = "center"; g.textBaseline = "middle";
  g.fillText(texto.slice(0, 22), 256, 48);
  const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: new THREE.CanvasTexture(c), depthTest: false }));
  s.scale.set(10, 1.9, 1);
  return s;
}

const grupo = new THREE.Group();
cena.add(grupo);
cena.add(etiquetaHub());
function etiquetaHub() { const e = etiqueta("SI Brain"); e.position.set(0, 11, 0); return e; }

let assinatura = "";
function montar(estado) {
  const nova = JSON.stringify([estado.projetos.map((p) => [p.nome, p.status, p.etapa, p.agente_ativo]), estado.agentes.map((a) => [a.nome, a.status, a.especialidade])]);
  if (nova === assinatura) return;
  assinatura = nova;
  grupo.clear();
  const n = Math.max(estado.projetos.length, 1);
  estado.projetos.forEach((p, i) => {
    const ang = (i / n) * Math.PI * 2;
    const x = Math.cos(ang) * 32, z = Math.sin(ang) * 32;
    const etapa = Math.min(10, Math.max(1, Number(String(p.etapa || "").match(/\d+/)?.[0]) || 1));
    const alt = 6 + etapa * 2; // a altura cresce com a etapa ("Etapa 3/5" -> 3)
    const pred = new THREE.Mesh(new THREE.BoxGeometry(8, alt, 8), new THREE.MeshStandardMaterial({ color: COR_STATUS[p.status] || 0xffffff }));
    pred.position.set(x, alt / 2, z);
    pred.userData = { titulo: p.nome, texto: `Status: ${p.status}. Etapa: ${p.etapa || "-"}. Agente ativo: ${p.agente_ativo || "nenhum"}.` };
    const et = etiqueta(p.nome); et.position.set(x, alt + 2, z);
    grupo.add(pred, et);
  });
  estado.agentes.forEach((a, i) => {
    const ang = (i / Math.max(estado.agentes.length, 1)) * Math.PI * 2;
    const m = new THREE.Mesh(new THREE.SphereGeometry(0.9, 16, 12), new THREE.MeshStandardMaterial({ color: COR_AGENTE[a.status] || 0xffffff }));
    m.position.set(Math.cos(ang) * 19, 1, Math.sin(ang) * 19);
    m.userData = { titulo: a.nome, texto: `Agente. Status: ${a.status}. ${a.especialidade || ""}` };
    grupo.add(m);
  });
}

async function atualizar() {
  try {
    const e = await (await fetch("/api/estado")).json();
    montar(e);
    const a = e.alertas;
    document.getElementById("resumo").innerHTML =
      `${e.projetos.length} projeto(s) · ${e.agentes.length} agente(s) · sinais de hoje: ` +
      ["VERDE", "AMARELO", "VERMELHO"].map((c) => `<span class="selo ${c}">${a[c]} ${c.toLowerCase()}</span>`).join(" ");
  } catch {
    document.getElementById("resumo").textContent = "sem conexão com o servidor";
  }
}
atualizar();
setInterval(atualizar, 3000);

const raio = new THREE.Raycaster();
render.domElement.addEventListener("click", (ev) => {
  raio.setFromCamera(new THREE.Vector2((ev.clientX / innerWidth) * 2 - 1, -(ev.clientY / innerHeight) * 2 + 1), camera);
  const alvo = raio.intersectObjects([...grupo.children, hub]).find((h) => h.object.userData.titulo);
  const f = document.getElementById("ficha");
  if (alvo) { f.style.display = "block"; f.textContent = ""; const b = document.createElement("b"); b.textContent = alvo.object.userData.titulo; f.append(b, document.createElement("br"), alvo.object.userData.texto); } // textContent: texto do cofre nunca vira HTML
  else f.style.display = "none";
});
addEventListener("resize", () => { camera.aspect = innerWidth / innerHeight; camera.updateProjectionMatrix(); render.setSize(innerWidth, innerHeight); });
(function laco() { hub.rotation.y += 0.004; controles.update(); render.render(cena, camera); requestAnimationFrame(laco); })();
